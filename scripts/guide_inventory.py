#!/usr/bin/env python3
"""Generate and check the CI/CD Cybersecurity Guide inventory page.

Reads the tool-mapping tables of a checkout of cdfoundation/CICD-Cybersecurity
and rewrites the generated blocks of the inventory page. Standard library only;
needs Python 3.10+. Guide content is untrusted: it is read as data, escaped
before it reaches the page, and never executed.
"""

from __future__ import annotations

import argparse
import difflib
import html
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PAGE = REPO_ROOT / "content/en/docs/tool-mapping/cybersecurity-guide-inventory.md"
GUIDE_REPO = "https://github.com/cdfoundation/CICD-Cybersecurity"
LIVE_SITE = "https://cybersecurity.cd.foundation/"
SITE_DOCS = "https://cybersecurity.cd.foundation/docs"
CHARTER_FILE = "CICD-Cybersecurity%20Technical%20Charter%20-%20LF%20Projects%206-18-2026.docx.pdf"
DOCS_DIR = Path("content/en/docs")
STANDARDS = ("SSDF", "CRA", "AI")
PHASE_NAMES = {1: "Code and Prebuild", 2: "Build and Deploy", 3: "Post Deployment"}
# Mapping-page directories (relative to DOCS_DIR) that legitimately have no table.
PAGES_WITHOUT_TABLE = {"CRA/Phase 1/Compliance Evidence Summary"}
CRA_AI_HEADER_END = "Suggested Open-Source Tools"
# Pipe tables on CRA and AI pages that are not mapping tables, by header row.
# Any other pipe table on a page the script parses is an error.
NON_MAPPING_HEADERS = {
    # CRA Phase 3, Vulnerability Disclosure and Regulatory Reporting
    ("Reporting Requirement", "Deadline", "Required Action"),
    # AI Phase 3, Continuous AI Vulnerability Management
    ("Security Consideration", "Software Vulnerability Management", "AI Behavioral Risk Management"),
}
BLOCKS = ("guide-version", "summary", "ssdf", "cra", "ai", "tools")
COLUMNS = ("ID", "Standard", "Phase", "Reference", "Requirement", "Mapped tools", "Source")
SUMMARY_COLUMNS = ("Standard", "Pages", "Tables", "Rows", "Tasks", "Rows with no tool")
TOOLS_COLUMNS = ("Tool name", "Links in guide", "Row IDs")
NO_TOOLS = "None mapped"

FRONT_MATTER_RE = re.compile(r"\A---\n(.*?\n)---\n", re.S)
TASK_RE = re.compile(r"^([A-Z]{2}\.\d+\.\d+)\b")
TEXT_TASK_RE = re.compile(r"^([A-Z]{2}\.\d+\.\d+)(?=:|\s|$)")
PRACTICE_BOLD_RE = re.compile(r"^\*\*([A-Z]{2}\.\d+)\*\*$")
PRACTICE_HEADING_RE = re.compile(r"^###\s+([A-Z]{2}\.\d+)\b:?\s*(.*?)\s*$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
FENCE_OPEN_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
FENCE_CLOSE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})\s*$")
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
ROW_ID_RE = re.compile(r"^\| ((?:SSDF|CRA|AI)-\S+?) \|")
LEDGER_ID_RE = re.compile(r"^(CRA|AI)-(\d+)-(\d+)$")
LEDGER_PATH = REPO_ROOT / "scripts/guide_inventory_ids.json"
LEDGER_VERSION = 1


class InventoryError(Exception):
    """A problem with the guide or the page that stops the run."""


@dataclass(frozen=True)
class GuideInfo:
    commit: str
    date: str


@dataclass(frozen=True)
class Page:
    standard: str
    phase: int
    rel: str
    path: Path
    link_title: str

    @property
    def url(self) -> str:
        segments = [hugo_urlize(part) for part in self.rel.split("/")]
        return f"{SITE_DOCS}/" + "/".join(segments) + "/"


@dataclass
class Row:
    standard: str
    phase: int
    page: Page
    reference: str
    requirement: str
    tools: list[tuple[str, str]]
    anchor: str = ""
    task_ids: list[str] = field(default_factory=list)
    practice: str = ""
    row_id: str = ""
    occurrence: int = 1
    # SSDF only: the description text of a practice with no marked-up title, else None.
    lead: str | None = None

    @property
    def source_url(self) -> str:
        return self.page.url + (f"#{self.anchor}" if self.anchor else "")

    @property
    def ledger_key(self) -> tuple[str, str, str, str, int]:
        return (self.standard, self.page.rel, self.reference, self.requirement, self.occurrence)


@dataclass
class Build:
    info: GuideInfo
    rows: list[Row]
    pages: dict[str, int]
    tables: dict[str, int]
    exceptions: dict[str, list[Page]]
    blocks: dict[str, str]
    ledger: list[dict]


# Text helpers ---------------------------------------------------------------


def collapse(text: str) -> str:
    return " ".join(text.split())


ENTITY_RE = re.compile(r"&(?:#[0-9]+|#[xX][0-9a-fA-F]+|[A-Za-z][A-Za-z0-9]*);")


def decode_entities(text: str) -> str:
    """Decode character references in Markdown source, once.

    Only terminated references are decoded, as CommonMark does. Text from the
    HTML parser is already decoded and must not go through this again.
    """
    return ENTITY_RE.sub(lambda m: html.unescape(m.group(0)), text)


def escape_plain(text: str) -> str:
    """Escape plain text so it renders as itself, with no Markdown, HTML or Hugo shortcode."""
    # "&" goes first so the entities added for braces are not escaped again.
    return text.replace("&", "&amp;").replace("{", "&#123;").replace("}", "&#125;")


def md_escape(text: str) -> str:
    """Escape untrusted guide text for a table cell or link text."""
    escaped = re.sub(r"([\\`*_\[\]<>|~])", r"\\\1", escape_plain(collapse(text)))
    # Hugo's Goldmark would turn bare URLs and www. names into links, so break their trigger text.
    return re.sub(r"www\.", "www&#46;", escaped.replace("://", "&#58;//"), flags=re.IGNORECASE)


def md_url(url: str) -> str:
    """Return a URL safe inside a Markdown link destination."""
    if not re.fullmatch(r"https?://\S+", url):
        raise InventoryError(f"refusing unexpected URL: {url!r}")
    url = escape_plain(url)
    return "".join(f"%{ord(c):02X}" if c in '()<>|\\`"' else c for c in url)


def github_slug(heading: str) -> str:
    """Heading ID as GitHub-style generators (and Hugo's default) make it."""
    text = re.sub(r"[^\w\- ]", "", heading.strip().lower())
    return text.replace(" ", "-")


def heading_id(heading: str, used: set[str]) -> str:
    """Anchor for a heading, numbered like Goldmark (Hugo's default): repeats get -1, -2, ...

    Every heading on the page must be passed in, in order, so the numbering matches.
    """
    base = github_slug(decode_entities(heading))
    if not base:
        return ""
    candidate, count = base, 0
    while candidate in used:
        count += 1
        candidate = f"{base}-{count}"
    used.add(candidate)
    return candidate


def hugo_urlize(text: str) -> str:
    return re.sub(r"\s+", "-", text.strip().lower())


def front_matter_value(text: str, key: str) -> str:
    match = FRONT_MATTER_RE.match(text)
    if not match:
        return ""
    found = re.search(rf"^{key}:\s*(.+?)\s*$", match.group(1), re.M)
    return found.group(1).strip('"') if found else ""


def split_cells(line: str, unescape: bool) -> list[str]:
    inner = line.strip()
    if inner.startswith("|"):
        inner = inner[1:]
    if inner.endswith("|") and not inner.endswith("\\|"):
        inner = inner[:-1]
    cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", inner)]
    if unescape:
        cells = [cell.replace("\\|", "|") for cell in cells]
    return cells


# Git and page discovery -----------------------------------------------------


def git_output(guide: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(guide), "-c", "core.fsmonitor=false", *args],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode:
        raise InventoryError(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout.strip()


def guide_info(guide: Path) -> GuideInfo:
    if not (guide / DOCS_DIR).is_dir():
        raise InventoryError(f"{guide} does not look like the guide checkout (no {DOCS_DIR})")
    if git_output(guide, "status", "--porcelain"):
        # The page records HEAD, so the files read must be exactly HEAD's files.
        raise InventoryError(f"{guide} has uncommitted or untracked changes; commit or stash them first")
    commit = git_output(guide, "rev-parse", "--verify", "HEAD^{commit}")
    stamp = git_output(guide, "log", "-1", "--format=%cI", commit)
    when = datetime.fromisoformat(stamp.replace("Z", "+00:00")).astimezone(timezone.utc)
    return GuideInfo(commit=commit, date=when.date().isoformat())


def reject_symlinks(guide: Path, path: Path) -> None:
    """Refuse a page whose path, from the checkout root down, passes through a symlink.

    The checkout root itself may be a symlink; choosing it is up to the caller.
    """
    current = guide
    for part in path.relative_to(guide).parts:
        current = current / part
        if current.is_symlink():
            raise InventoryError(f"refusing symlinked path in the guide: {current}")


def discover_pages(guide: Path) -> list[Page]:
    docs = guide / DOCS_DIR
    pages: list[Page] = []
    for standard in STANDARDS:
        for path in sorted((docs / standard).glob("Phase */*/_index.md")):
            reject_symlinks(guide, path)
            rel = path.parent.relative_to(docs).as_posix()
            phase_dir = path.parent.parent.name
            found = re.fullmatch(r"Phase (\d+)", phase_dir)
            phase = int(found.group(1)) if found else 0
            if phase not in PHASE_NAMES:
                raise InventoryError(
                    f"{path.parent.parent}: unexpected phase directory {phase_dir!r}; "
                    f"expected {', '.join(f'Phase {n}' for n in sorted(PHASE_NAMES))}"
                )
            text = path.read_text(encoding="utf-8")
            link_title = front_matter_value(text, "linkTitle") or path.parent.name
            pages.append(Page(standard, phase, rel, path, link_title))
    return pages


# Parsers --------------------------------------------------------------------


class _CellParser(HTMLParser):
    """Collects the <td> cells of one SSDF table as token lists."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.cells: list[list[tuple]] = []
        self._cell: list[tuple] | None = None
        self._strong: list[str] | None = None
        self._link: tuple[str, list[str]] | None = None

    def handle_starttag(self, tag, attrs):
        if tag == "td":
            self._cell = []
            self.cells.append(self._cell)
        elif self._cell is None:
            return
        elif tag == "strong":
            self._strong = []
        elif tag == "a":
            self._link = ((dict(attrs).get("href") or "").strip(), [])

    def handle_endtag(self, tag):
        if tag == "td":
            self._cell = None
        elif self._cell is None:
            return
        elif tag == "strong" and self._strong is not None:
            self._cell.append(("strong", collapse("".join(self._strong))))
            self._strong = None
        elif tag == "a" and self._link is not None:
            href, parts = self._link
            self._cell.append(("link", href, collapse("".join(parts))))
            self._link = None

    def handle_data(self, data):
        if self._cell is None:
            return
        if self._link is not None:
            self._link[1].append(data)
        elif self._strong is not None:
            self._strong.append(data)
        else:
            self._cell.append(("text", data))


def parse_ssdf_table(table_html: str, where: str) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
    """Return ([(task_id, note)], [(tool_name, href)]) for one SSDF table.

    A task starts at a <strong> label ("PW.1.1:") or at a text block that starts
    with "XX.n.n:" and is not labelled elsewhere in the table. A bare "XX.n.n"
    that repeats a labelled task is body text. Tools are the link texts of the
    cells that hold no task.
    """
    parser = _CellParser()
    parser.feed(table_html)
    parser.close()
    cells = parser.cells
    labelled = {
        TASK_RE.match(token[1]).group(1)
        for tokens in cells for token in tokens
        if token[0] == "strong" and TASK_RE.match(token[1])
    }
    tasks: list[tuple[str, str]] = []
    tools: list[tuple[str, str]] = []
    for tokens in cells:
        if not any(token[0] == "strong" and TASK_RE.match(token[1]) for token in tokens):
            for token in tokens:
                if token[0] == "text" and TEXT_TASK_RE.match(token[1].strip()):
                    raise InventoryError(f"{where}: task-like text in a tool cell: {token[1].strip()[:40]!r}")
            tools.extend(
                (token[2], token[1]) for token in tokens if token[0] == "link" and token[2]
            )
            continue
        starts: list[tuple[int, str, str]] = []  # (token index, task ID, text after the ID)
        for index, token in enumerate(tokens):
            if token[0] == "strong" and TASK_RE.match(token[1]):
                starts.append((index, TASK_RE.match(token[1]).group(1), ""))
            elif token[0] == "text":
                text = token[1].strip()
                match = TEXT_TASK_RE.match(text)
                if not match or match.group(1) in labelled:
                    continue
                task_id, rest = match.group(1), text[len(match.group(1)):]
                if not rest.startswith(":"):
                    raise InventoryError(f"{where}: {task_id} in a task cell is not a recognised task")
                starts.append((index, task_id, rest[1:]))
        for position, (index, task_id, rest) in enumerate(starts):
            end = starts[position + 1][0] if position + 1 < len(starts) else len(tokens)
            body = collapse("".join([rest] + [t[1] for t in tokens[index + 1:end] if t[0] == "text"]))
            body = body.lstrip(": ").strip()
            note = re.split(r"\.(?:\s|$)", body)[0] if body.lower().startswith("moved to") else ""
            tasks.append((task_id, note))
    return tasks, tools


def parse_ssdf_page(page: Page, text: str) -> tuple[list[Row], int]:
    lines = text.splitlines()
    rows: list[Row] = []
    practice = None  # (practice_id, title or None, anchor, marker line index)
    used_ids: set[str] = set()
    heading_anchor = ""
    marks = fenced_lines(lines)
    index = 0
    while index < len(lines):
        if marks[index]:
            index += 1
            continue
        line = lines[index].strip()
        found = HEADING_RE.match(line)
        if found:
            heading_anchor = heading_id(found.group(2), used_ids)
        bold = PRACTICE_BOLD_RE.match(line)
        heading = PRACTICE_HEADING_RE.match(line)
        if bold:
            practice = (bold.group(1), None, "", index)
        elif heading:
            practice = (
                heading.group(1),
                collapse(decode_entities(heading.group(2))),
                heading_anchor,
                index,
            )
        elif "<table" in lines[index]:
            where = f"{page.rel}: line {index + 1}"
            if practice is None:
                raise InventoryError(f"{where}: table without a practice marker")
            stop = next((j for j in range(index, len(lines)) if "</table>" in lines[j]), None)
            if stop is None:
                raise InventoryError(f"{where}: table is not closed")
            practice_id, title, anchor, marker = practice
            lead = None
            if title is None:
                between = "\n".join(lines[marker + 1:index])
                strong = re.search(r"<strong>(.*?)</strong>", between, re.S)
                # Some practices have no marked-up title; the guide runs it into the description.
                # build() fills these in from the other phases once every page is read.
                if strong:
                    title = collapse(decode_entities(strong.group(1))).rstrip(":").strip()
                else:
                    title = ""
                    lead = collapse(decode_entities(re.sub(r"<[^>]*>", " ", between)))
            tasks, tools = parse_ssdf_table("\n".join(lines[index:stop + 1]), where)
            task_ids = [task_id for task_id, _ in tasks]
            for task_id in task_ids:
                if not task_id.startswith(practice_id + "."):
                    raise InventoryError(f"{where}: task {task_id} is not under {practice_id}")
            if len(set(task_ids)) != len(task_ids):
                raise InventoryError(f"{where}: duplicate task IDs")
            rows.append(
                Row(
                    standard="SSDF",
                    phase=page.phase,
                    page=page,
                    reference=", ".join(
                        f"{tid} ({note})" if note else tid for tid, note in tasks
                    ),
                    requirement=title,
                    tools=list(dict.fromkeys(tools)),
                    anchor=anchor,
                    task_ids=task_ids,
                    practice=practice_id,
                    lead=lead,
                )
            )
            practice = None
            index = stop + 1
            continue
        index += 1
    return rows, len(rows)


def fenced_lines(lines: list[str]) -> list[bool]:
    """Mark each line that is inside a fenced code block, fence lines included.

    A block closes only on a fence of the same character that is at least as long as its opening fence.
    An unclosed block runs to the end of the page, as in CommonMark.
    """
    marks: list[bool] = []
    fence: tuple[str, int] | None = None  # (fence character, length) of the open block
    for line in lines:
        if fence is None:
            opening = FENCE_OPEN_RE.match(line)
            if opening and not (opening.group(1)[0] == "`" and "`" in opening.group(2)):
                fence = (opening.group(1)[0], len(opening.group(1)))
                marks.append(True)
            else:
                marks.append(False)
        else:
            closing = FENCE_CLOSE_RE.match(line)
            if closing and closing.group(1)[0] == fence[0] and len(closing.group(1)) >= fence[1]:
                fence = None
            marks.append(True)
    return marks


def indent_of(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def is_table_delimiter(line: str) -> bool:
    """A GFM delimiter row: dash cells with optional colons, at least one pipe, at most 3 spaces of indent."""
    if "|" not in line or indent_of(line) > 3:
        return False
    return all(re.fullmatch(r":?-+:?", cell) for cell in split_cells(line, False))


def table_starts(lines: list[str], marks: list[bool], index: int) -> bool:
    """True if a GFM table starts at lines[index]: a header row, then a delimiter row with as many cells."""
    if marks[index] or index + 1 >= len(lines) or marks[index + 1]:
        return False
    header, delimiter = lines[index], lines[index + 1]
    return (
        header.strip() != "" and indent_of(header) <= 3 and is_table_delimiter(delimiter)
        and len(split_cells(header, False)) == len(split_cells(delimiter, False))
    )


def table_end(lines: list[str], marks: list[bool], start: int) -> int:
    """Index of the first line after the table body whose first body row is lines[start].

    As in GFM, the body runs until a blank line, a heading or a fenced block.
    """
    index = start
    while (index < len(lines) and not marks[index] and lines[index].strip()
           and not HEADING_RE.match(lines[index])):
        index += 1
    return index


def parse_markdown_page(page: Page, text: str) -> tuple[list[Row], int]:
    lines = text.splitlines()
    marks = fenced_lines(lines)
    rows: list[Row] = []
    tables = 0
    anchor = ""
    used_ids: set[str] = set()
    index = 0
    while index < len(lines):
        if marks[index]:
            index += 1
            continue
        line = lines[index]
        found = HEADING_RE.match(line)
        if found:
            anchor = heading_id(found.group(2), used_ids)
        elif table_starts(lines, marks, index):
            header = split_cells(line, True)
            body_end = table_end(lines, marks, index + 2)
            if header[-1:] == [CRA_AI_HEADER_END]:
                if len(header) != 4:
                    raise InventoryError(f"{page.rel}: line {index + 1} header has {len(header)} cells")
                tables += 1
                for number in range(index + 2, body_end):
                    cells = split_cells(lines[number], True)
                    if len(cells) != 4:
                        raise InventoryError(
                            f"{page.rel}: line {number + 1} has {len(cells)} cells, expected 4"
                        )
                    # Links are parsed from the raw cell; only the parts are decoded.
                    rest = decode_entities(MD_LINK_RE.sub("", cells[3]))
                    if re.sub(r"[,\s]", "", rest):
                        raise InventoryError(
                            f"{page.rel}: line {number + 1} has tool text outside links: {rest.strip()!r}"
                        )
                    rows.append(
                        Row(
                            standard=page.standard,
                            phase=page.phase,
                            page=page,
                            reference=decode_entities(cells[0]),
                            requirement=decode_entities(cells[1]),
                            tools=list(dict.fromkeys(
                                (collapse(decode_entities(n)), decode_entities(u))
                                for n, u in MD_LINK_RE.findall(cells[3])
                            )),
                            anchor=anchor,
                        )
                    )
                index = body_end
                continue
            if tuple(header) not in NON_MAPPING_HEADERS:
                raise InventoryError(
                    f"{page.rel}: line {index + 1} is a table with an unrecognised header "
                    f"{' | '.join(header)!r}; map it or add it to NON_MAPPING_HEADERS"
                )
            index = body_end
            continue
        index += 1
    return rows, tables


# IDs ------------------------------------------------------------------------


def ledger_key_of(entry: dict) -> tuple:
    return (entry["standard"], entry["page"], entry["reference"], entry["activity"], entry["occurrence"])


def ledger_sort_key(entry: dict) -> tuple:
    match = LEDGER_ID_RE.match(entry["id"])
    return (entry["standard"], int(match.group(2)), int(match.group(3)))


def load_ledger(path: Path) -> list[dict]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise InventoryError(f"{path} is not valid JSON: {exc}") from exc
    if not isinstance(data, dict) or data.get("version") != LEDGER_VERSION or not isinstance(data.get("entries"), list):
        raise InventoryError(f"{path} has an unexpected format")
    entries = data["entries"]
    for entry in entries:
        if not isinstance(entry, dict) or not LEDGER_ID_RE.match(str(entry.get("id", ""))):
            raise InventoryError(f"{path} has a malformed entry: {entry!r}")
    if len({e["id"] for e in entries}) != len(entries) or len({ledger_key_of(e) for e in entries}) != len(entries):
        raise InventoryError(f"{path} has duplicate IDs or keys")
    return entries


def ledger_text(entries: list[dict]) -> str:
    ordered = sorted(entries, key=ledger_sort_key)
    return json.dumps({"version": LEDGER_VERSION, "entries": ordered}, indent=2, ensure_ascii=False) + "\n"


def assign_ids(rows: list[Row], old_entries: list[dict]) -> list[dict]:
    """Give each row its ID and return the updated ledger.

    Three passes, in order:
    1. An exact match on (standard, page, reference, activity, occurrence).
    2. A unique pair on (standard, page, activity): exactly one unmatched row
       and exactly one unclaimed entry (retired or not) with that activity on
       that page. The entry takes the row's reference and occurrence. Two or
       more candidates on either side are never paired.
    3. Every other row gets a new ID above the all-time maximum.
    Entries nothing claims are kept and marked retired, so their IDs are never
    allocated again.
    """
    entries = [dict(entry) for entry in old_entries]
    by_key = {ledger_key_of(entry): entry for entry in entries}
    highest: dict[tuple[str, int], int] = defaultdict(int)
    for entry in entries:
        match = LEDGER_ID_RE.match(entry["id"])
        highest[(match.group(1), int(match.group(2)))] = max(
            highest[(match.group(1), int(match.group(2)))], int(match.group(3)))
        entry["retired"] = True
    claimed: set[str] = set()

    def claim(row: Row, entry: dict) -> None:
        entry["retired"] = False
        entry["reference"] = row.reference
        entry["occurrence"] = row.occurrence
        claimed.add(entry["id"])
        row.row_id = entry["id"]

    unmatched: list[Row] = []
    for row in rows:
        if row.standard == "SSDF":
            row.row_id = f"SSDF-{row.phase}-{row.practice}"
            continue
        entry = by_key.get(row.ledger_key)
        if entry is not None and entry["id"] not in claimed:
            claim(row, entry)
        else:
            unmatched.append(row)

    row_groups: dict[tuple, list[Row]] = defaultdict(list)
    for row in unmatched:
        row_groups[(row.standard, row.page.rel, row.requirement)].append(row)
    entry_groups: dict[tuple, list[dict]] = defaultdict(list)
    for entry in entries:
        if entry["id"] not in claimed:
            entry_groups[(entry["standard"], entry["page"], entry["activity"])].append(entry)
    still_unmatched: list[Row] = []
    for row in unmatched:
        triple = (row.standard, row.page.rel, row.requirement)
        if len(row_groups[triple]) == 1 and len(entry_groups[triple]) == 1 and entry_groups[triple][0]["id"] not in claimed:
            claim(row, entry_groups[triple][0])
        else:
            still_unmatched.append(row)

    for row in still_unmatched:
        key = (row.standard, row.phase)
        highest[key] += 1
        entry = {
            "id": f"{row.standard}-{row.phase}-{highest[key]:02d}",
            "standard": row.standard,
            "page": row.page.rel,
            "reference": row.reference,
            "activity": row.requirement,
            "occurrence": row.occurrence,
            "retired": False,
        }
        entries.append(entry)
        claim(row, entry)
    seen = [row.row_id for row in rows]
    if len(set(seen)) != len(seen):
        raise InventoryError("duplicate row IDs were assigned")
    return sorted(entries, key=ledger_sort_key)


# Rendering ------------------------------------------------------------------


def header_line(columns: tuple[str, ...]) -> str:
    return "| " + " | ".join(columns) + " |"


def separator_line(count: int) -> str:
    return "| " + " | ".join(["---"] * count) + " |"


def render_table(rows: list[Row]) -> str:
    lines = [header_line(COLUMNS), separator_line(len(COLUMNS))]
    for row in rows:
        names = list(dict.fromkeys(name for name, _ in row.tools))
        tools = ", ".join(md_escape(name) for name in names) or NO_TOOLS
        source = f"[{md_escape(row.page.link_title)}, Phase {row.phase}]({md_url(row.source_url)})"
        cells = [
            row.row_id,
            row.standard,
            f"Phase {row.phase} ({PHASE_NAMES[row.phase]})",
            md_escape(row.reference),
            md_escape(row.requirement),
            tools,
            source,
        ]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def render_tools(rows: list[Row]) -> tuple[str, dict]:
    index: dict[str, dict[str, list[str]]] = {}
    for row in rows:
        for name, url in row.tools:
            entry = index.setdefault(name, {"urls": [], "ids": []})
            if url and url not in entry["urls"]:
                entry["urls"].append(url)
            if row.row_id not in entry["ids"]:
                entry["ids"].append(row.row_id)
    lines = [header_line(TOOLS_COLUMNS), separator_line(len(TOOLS_COLUMNS))]
    for name in sorted(index, key=lambda n: (n.casefold(), n)):
        entry = index[name]
        links = ", ".join(
            f"[{md_escape(name)}]({md_url(url)})" for url in entry["urls"]
        ) or "No link in guide"
        lines.append(f"| {md_escape(name)} | {links} | {', '.join(entry['ids'])} |")
    return "\n".join(lines), index


def render_blocks(build_rows: list[Row], info: GuideInfo, pages, tables, exceptions) -> dict[str, str]:
    by_std = {std: [r for r in build_rows if r.standard == std] for std in STANDARDS}
    tree = f"{GUIDE_REPO}/tree/{info.commit}"
    charter = f"{GUIDE_REPO}/blob/{info.commit}/{CHARTER_FILE}"
    license_file = f"{GUIDE_REPO}/blob/{info.commit}/LICENSE"
    blocks = {
        "guide-version": "\n".join([
            f"- Commit: `{info.commit}`, committed {info.date} (UTC).",
            f"- [Source tree at this commit]({md_url(tree)}).",
            f"- Source links point to the [live guide]({LIVE_SITE}), which may be newer than this commit.",
            f"- Adapted from the [CI/CD Cybersecurity Guide]({LIVE_SITE}) by the CD Foundation CI/CD Cybersecurity SIG "
            "and its contributors, at the commit above.",
            "- Licence: the guide's charter makes its documentation available under "
            "[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) "
            f"([charter at this commit]({md_url(charter)})); "
            f"its repository is licensed [Apache-2.0]({md_url(license_file)}). "
            "The guide's site footer says \"CD Foundation | Apache-2.0 license\", which differs from the "
            "charter's CC BY 4.0 statement for documentation.",
            "- Warranty: the restated content is provided as-is, without warranty of any kind.",
            "- Changes: the guide's mapping tables are restated as one table per chapter, with SSDF rows per "
            "practice. The CI/CD Implementation column, SSDF task text, per-tool descriptions, and the platform "
            "and language labels that group SSDF tool links are omitted.",
            "- Tool names are copied as the guide writes them, with whitespace normalised and duplicate names "
            "within a row merged. Links are listed once, in the Tools index, rather than in each row.",
            "- Row IDs, phase names, the Tools index, source links, the \"None mapped\" placeholder, the title "
            "taken from another phase for an SSDF row whose practice has no marked-up title in its own phase, "
            "the title placeholder \"PW.4 (title not marked up in the guide)\" used when no such title applies, "
            "the annotations on SSDF rows (such as \"(Moved to ...)\"), and the \"Listed in "
            "this section without a mapping table\" note under the CRA table are additions. The guide's "
            "maintainers have not reviewed or endorsed this page.",
            "- This page's own text is licensed under this repository's "
            "[Apache-2.0 licence](https://github.com/cdfoundation/Platform-Engineering/blob/main/LICENSE).",
        ]),
    }
    tools_text, index = render_tools(build_rows)
    task_pairs = sum(len(r.task_ids) for r in by_std["SSDF"])
    distinct_tasks = {tid for r in by_std["SSDF"] for tid in r.task_ids}
    summary = [header_line(SUMMARY_COLUMNS), separator_line(len(SUMMARY_COLUMNS))]
    total = [0, 0, 0, 0]
    for std in STANDARDS:
        rows = by_std[std]
        no_tool = sum(1 for r in rows if not r.tools)
        tasks = str(task_pairs) if std == "SSDF" else "n/a"
        summary.append(f"| {std} | {pages[std]} | {tables[std]} | {len(rows)} | {tasks} | {no_tool} |")
        total = [total[0] + pages[std], total[1] + tables[std], total[2] + len(rows), total[3] + no_tool]
    summary.append(f"| Total | {total[0]} | {total[1]} | {total[2]} | {task_pairs} | {total[3]} |")
    blocks["summary"] = "\n".join(summary) + (
        f"\n\nSSDF task IDs: {len(distinct_tasks)} distinct, {task_pairs} (phase, task) pairs. "
        f"Distinct tool-name strings: {len(index)}."
    )
    blocks["ssdf"] = render_table(by_std["SSDF"])
    cra = render_table(by_std["CRA"])
    if exceptions.get("CRA"):
        links = ", ".join(f"[{md_escape(p.link_title)}, Phase {p.phase}]({md_url(p.url)})"
                          for p in exceptions["CRA"])
        cra += f"\n\nListed in this section without a mapping table: {links}."
    blocks["cra"] = cra
    blocks["ai"] = render_table(by_std["AI"])
    blocks["tools"] = tools_text
    return blocks


# Page handling --------------------------------------------------------------


def block_marker_count(text: str, name: str) -> int:
    begin = f"<!-- BEGIN GENERATED: {name} -->"
    end = f"<!-- END GENERATED: {name} -->"
    if text.count(begin) != text.count(end):
        raise InventoryError(f"unbalanced generated markers for {name}")
    return text.count(begin)


def block_span(text: str, name: str) -> tuple[int, int]:
    begin = f"<!-- BEGIN GENERATED: {name} -->"
    end = f"<!-- END GENERATED: {name} -->"
    if text.count(begin) != 1 or text.count(end) != 1:
        raise InventoryError(f"page needs exactly one BEGIN and END marker for block '{name}'")
    start = text.index(begin) + len(begin)
    stop = text.index(end)
    if stop < start:
        raise InventoryError(f"END marker precedes BEGIN marker for block '{name}'")
    return start, stop


def block_body(text: str, name: str) -> str:
    start, stop = block_span(text, name)
    return text[start:stop].strip("\n")


def replace_block(text: str, name: str, body: str) -> str:
    start, stop = block_span(text, name)
    return text[:start] + "\n" + body + "\n" + text[stop:]


def page_guide_commit(text: str) -> str:
    match = FRONT_MATTER_RE.match(text)
    found = re.search(r'^guide_commit:\s*"?([^"\s]*)"?\s*$', match.group(1), re.M) if match else None
    return found.group(1) if found else ""


def set_front_matter(text: str, info: GuideInfo) -> str:
    match = FRONT_MATTER_RE.match(text)
    if not match:
        raise InventoryError("page has no front matter")
    front = match.group(1)
    for key, value in (("guide_commit", info.commit), ("guide_commit_date", info.date)):
        front, count = re.subn(rf"^{key}:.*$", f'{key}: "{value}"', front, count=1, flags=re.M)
        if count != 1:
            raise InventoryError(f"page front matter needs a {key} line")
    return "---\n" + front + "---\n" + text[match.end():]


def resolve_ssdf_titles(rows: list[Row]) -> None:
    """Give each SSDF row whose practice has no marked-up title in its own phase the title from another phase.

    That is the practice's marked-up title on another phase's page, if the row's description starts with
    it. Otherwise the row gets a placeholder.
    """
    marked: dict[str, list[tuple[int, str]]] = defaultdict(list)
    for row in rows:
        if row.standard == "SSDF" and row.lead is None:
            marked[row.practice].append((row.phase, row.requirement))
    for row in rows:
        if row.standard != "SSDF" or row.lead is None:
            continue
        found = [title for phase, title in marked[row.practice]
                 if phase != row.phase and title and row.lead.startswith(title)]
        row.requirement = max(found, key=len) if found else f"{row.practice} (title not marked up in the guide)"


def build(guide: Path, ledger_entries: list[dict]) -> Build:
    info = guide_info(guide)
    rows: list[Row] = []
    pages = {std: 0 for std in STANDARDS}
    tables = {std: 0 for std in STANDARDS}
    exceptions: dict[str, list[Page]] = defaultdict(list)
    for page in discover_pages(guide):
        text = page.path.read_text(encoding="utf-8")
        if page.standard == "SSDF":
            found, count = parse_ssdf_page(page, text)
        else:
            found, count = parse_markdown_page(page, text)
        pages[page.standard] += 1
        tables[page.standard] += count
        if page.rel in PAGES_WITHOUT_TABLE:
            if count:
                raise InventoryError(f"{page.rel} now has a table; drop it from PAGES_WITHOUT_TABLE")
            exceptions[page.standard].append(page)
            continue
        if not count:
            raise InventoryError(f"{page.rel}: no mapping table found")
        rows.extend(found)
    resolve_ssdf_titles(rows)
    occurrences: dict[tuple, int] = defaultdict(int)
    for row in rows:
        occurrences[(row.standard, row.page.rel, row.reference, row.requirement)] += 1
        row.occurrence = occurrences[(row.standard, row.page.rel, row.reference, row.requirement)]
    ledger = assign_ids(rows, ledger_entries)
    blocks = render_blocks(rows, info, pages, tables, exceptions)
    return Build(info, rows, pages, tables, exceptions, blocks, ledger)


def row_ids_in(body: str) -> list[str]:
    return [m.group(1) for m in map(ROW_ID_RE.match, body.splitlines()) if m]


# Modes ----------------------------------------------------------------------


def page_row_ids(page_text: str) -> list[str]:
    ids: list[str] = []
    for name in ("cra", "ai"):
        if block_marker_count(page_text, name):
            ids += [i for i in row_ids_in(block_body(page_text, name)) if not i.startswith("SSDF-")]
    return ids


def ledger_for_update(ledger_path: Path, page_text: str, init_ledger: bool) -> list[dict]:
    if ledger_path.exists():
        return load_ledger(ledger_path)
    if page_row_ids(page_text) and not init_ledger:
        raise InventoryError(
            f"ID ledger {ledger_path} is missing, but the page already has CRA/AI row IDs. "
            "Restore the ledger from git. Use --init-ledger only to start a new ledger; "
            "that renumbers rows."
        )
    return []


def stage_write(path: Path, text: str) -> Path:
    """Write text to a temporary file beside path and return it. path itself is not touched."""
    fd, name = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    tmp = Path(name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
        # mkstemp makes the file 0600; keep an existing target's mode, and give a new file the usual 0644.
        os.chmod(tmp, stat.S_IMODE(path.stat().st_mode) if path.exists() else 0o644)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise
    return tmp


def write_all(writes: list[tuple[Path, str]]) -> None:
    """Stage every file, then swap each into place with os.replace.

    If staging fails, no target has changed. Temporary files are removed on every path.
    """
    staged: list[tuple[Path, Path]] = []
    try:
        for target, body in writes:
            staged.append((target, stage_write(target, body)))
        for target, tmp in staged:
            os.replace(tmp, target)
    finally:
        for _, tmp in staged:
            tmp.unlink(missing_ok=True)


def update(guide: Path, page_path: Path, ledger_path: Path, init_ledger: bool) -> int:
    text = page_path.read_text(encoding="utf-8")
    result = build(guide, ledger_for_update(ledger_path, text, init_ledger))
    new = set_front_matter(text, result.info)
    for name in BLOCKS:
        new = replace_block(new, name, result.blocks[name])
    wanted = ledger_text(result.ledger)
    writes: list[tuple[Path, str]] = []
    if new != text:
        writes.append((page_path, new))
    ledger_changed = not ledger_path.exists() or ledger_path.read_text(encoding="utf-8") != wanted
    if ledger_changed:
        writes.append((ledger_path, wanted))
    write_all(writes)
    if new == text:
        print(f"unchanged: {page_path} (guide {result.info.commit})")
    else:
        print(f"updated: {page_path} (guide {result.info.commit})")
    if ledger_changed:
        print(f"updated: {ledger_path}")
    return 0


def check(guide: Path, page_path: Path, ledger_path: Path) -> int:
    if not ledger_path.exists():
        print(f"ID ledger is missing: {ledger_path}. Restore it from git (git checkout -- {ledger_path}); "
              "do not regenerate it, because that renumbers rows.")
        return 1
    text = page_path.read_text(encoding="utf-8")
    result = build(guide, load_ledger(ledger_path))
    problems = 0
    recorded = page_guide_commit(text)
    if recorded != result.info.commit:
        print(f"commit mismatch: checkout HEAD is {result.info.commit}, page guide_commit is {recorded or '(none)'}")
        problems += 1
    recorded_date = front_matter_value(text, "guide_commit_date")
    if recorded_date != result.info.date:
        print(f"commit date mismatch: checkout commit is dated {result.info.date}, "
              f"page guide_commit_date is {recorded_date or '(none)'}")
        problems += 1
    if ledger_path.read_text(encoding="utf-8") != ledger_text(result.ledger):
        print(f"ID ledger is out of date: {ledger_path}; run the generator and commit the result")
        problems += 1
    for name in BLOCKS:
        current = block_body(text, name)
        expected = result.blocks[name]
        if current == expected:
            continue
        problems += 1
        print(f"generated block '{name}' differs from the guide")
        if name in ("ssdf", "cra", "ai"):
            current_ids, expected_ids = set(row_ids_in(current)), set(row_ids_in(expected))
            if expected_ids - current_ids:
                print("  missing row IDs: " + ", ".join(sorted(expected_ids - current_ids)))
            if current_ids - expected_ids:
                print("  extra row IDs: " + ", ".join(sorted(current_ids - expected_ids)))
        diff = list(difflib.unified_diff(current.splitlines(), expected.splitlines(),
                                         "page", "generated", lineterm="", n=0))
        for line in diff[:40]:
            print("  " + line)
    if problems:
        print("inventory page is out of date; run scripts/guide_inventory.py --guide <checkout>")
        return 1
    print(f"inventory page matches guide commit {result.info.commit}")
    return 0


def check_links(page_path: Path) -> int:
    text = page_path.read_text(encoding="utf-8")
    urls: list[str] = []
    for name in ("ssdf", "cra", "ai"):
        for url in re.findall(r"\]\((https://cybersecurity\.cd\.foundation/docs/[^)]+)\)",
                              block_body(text, name)):
            if url not in urls:
                urls.append(url)
    cache: dict[str, str | None] = {}
    failures = 0
    for url in urls:
        base, _, anchor = url.partition("#")
        if base not in cache:
            request = urllib.request.Request(base, headers={"User-Agent": "guide-inventory-link-check"})
            try:
                with urllib.request.urlopen(request, timeout=30) as response:
                    cache[base] = response.read().decode("utf-8", errors="replace") if response.status == 200 else None
                    if response.status != 200:
                        print(f"FAIL {base}: status {response.status}")
            except (urllib.error.URLError, OSError) as exc:
                print(f"FAIL {base}: {exc}")
                cache[base] = None
        body = cache[base]
        if body is None:
            failures += 1
            continue
        if anchor and f'id="{anchor}"' not in body:
            print(f"FAIL {url}: anchor not present")
            failures += 1
        else:
            print(f"OK {url}")
    print(f"{len(urls)} source URLs checked, {failures} failed")
    return 1 if failures else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--guide", type=Path, help="checkout of cdfoundation/CICD-Cybersecurity")
    parser.add_argument("--page", type=Path, default=DEFAULT_PAGE, help="inventory page to update")
    parser.add_argument("--ledger", type=Path, default=LEDGER_PATH, help="committed row-ID ledger")
    parser.add_argument("--init-ledger", action="store_true",
                        help="start a new ID ledger even though the page has row IDs (renumbers rows)")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="fail if the page is not what the guide generates")
    mode.add_argument("--check-links", action="store_true", help="GET every source URL and anchor (network)")
    args = parser.parse_args(argv)
    try:
        if args.check_links:
            return check_links(args.page)
        if args.guide is None:
            parser.error("--guide is required")
        if args.init_ledger and args.check:
            parser.error("--init-ledger cannot be used with --check")
        if args.check:
            return check(args.guide, args.page, args.ledger)
        return update(args.guide, args.page, args.ledger, args.init_ledger)
    except InventoryError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
