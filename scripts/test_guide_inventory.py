"""Unit tests for guide_inventory.py. Fixtures are built in temporary directories."""

import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import guide_inventory as gi

PAGE_SKELETON = """---
title: "Inventory"
guide_repository: https://github.com/cdfoundation/CICD-Cybersecurity
guide_commit: ""
guide_commit_date: ""
---

# Inventory

<!-- BEGIN GENERATED: guide-version -->
<!-- END GENERATED: guide-version -->

<!-- BEGIN GENERATED: summary -->
<!-- END GENERATED: summary -->

<!-- BEGIN GENERATED: ssdf -->
<!-- END GENERATED: ssdf -->

<!-- BEGIN GENERATED: cra -->
<!-- END GENERATED: cra -->

<!-- BEGIN GENERATED: ai -->
<!-- END GENERATED: ai -->

<!-- BEGIN GENERATED: tools -->
<!-- END GENERATED: tools -->
"""

SSDF_PAGE = """---
title: "Produce"
linkTitle: "Produce Well-Secured Software (PW)"
---

**PW.1**

<strong>Design Software to Meet Security Requirements</strong>: Text.

<table style="width:100%">
  <tr>
    <th style="width: 30%">Tasks</th>
    <th style="width: 70%">Tools</th>
  </tr>
  <tr>
    <td rowspan="2">
      <strong>PW.1.1</strong>:
      <p>Identify security requirements.</p>
      <strong>PW.1.2</strong>:
      <p>Analyze design risk.</p>
      <strong>PW.1.3</strong>:
      <p>Review the design.</p>
    </td>
    <td>
      <p><a href="https://example.com/syft">Syft</a></p>
      <p>Requirements tool. (Meets PW.1.1 and PW.1.2)</p>
    </td>
  </tr>
  <tr>
    <td>
      <p><a href="https://example.com/grype"> Grype </a> and <a href="https://example.com/syft">Syft</a></p>
    </td>
  </tr>
</table>
"""

UNLABELLED_PAGE = """**RV.1**

<strong>Identify and Confirm Vulnerabilities</strong>: Text.

<table style="width:100%">
  <tr>
    <th>Tasks</th>
    <th>Tools</th>
  </tr>
  <tr>
    <td rowspan="2">
      <strong>RV.1.1:</strong>
      <p>Gather information.</p>
      <p>RV.1.2: Review, analyze, and/or test the code.</p>
      <strong>RV.1.3:</strong>
      <p>RV.1.1 Gather information from users.</p>
    </td>
    <td>
      <p><a href="https://example.com/osv">OSV-Scanner</a></p>
    </td>
  </tr>
</table>
"""

UNKNOWN_TASK_PAGE = UNLABELLED_PAGE.replace(
    "<p>RV.1.2: Review, analyze, and/or test the code.</p>",
    "<p>RV.1.7 Review the code without a colon.</p>",
)

TOOL_CELL_TASK_PAGE = UNLABELLED_PAGE.replace(
    "<p><a href=\"https://example.com/osv\">OSV-Scanner</a></p>",
    "<p><a href=\"https://example.com/osv\">OSV-Scanner</a></p><p>RV.1.9: stray task text</p>",
)

MOVED_PAGE = """**PW.4**

<strong>Reuse Existing Software</strong>: Text.

<table style="width:100%">
  <tr>
    <th>Tasks</th>
    <th>Tools</th>
  </tr>
  <tr>
    <td>
      <strong>PW.4.3:</strong>
      <p>Moved to PW.1.3</p>
    </td>
    <td>
      <p><a href="https://example.com/x">Tool X</a></p>
    </td>
  </tr>
</table>
"""

CRA_PAGE = """---
title: "SBOM"
linkTitle: "SBOM Generation and Management"
---

### SBOM - Phase 2

#### CRA Requirements and Open-Source Tooling

| CRA Reference | Security Activity | CI/CD Implementation | Suggested Open-Source Tools |
|---|---|---|---|
| Annex I, Part II(1) | SBOM generation | Generate SBOMs. | [Syft](https://github.com/anchore/syft), [SPDX](https://spdx.dev/) |
| Article 31 | SBOM retention | Keep SBOMs. | |

#### Expected Compliance Evidence

- Evidence.
"""

AI_PAGE = """---
title: "Agents"
linkTitle: "Agents"
---

## Behaviour

### Behavioural Requirements and Open-Source Tooling

| Framework Reference | Security Activity | CI/CD Implementation | Suggested Open-Source Tools |
|---|---|---|---|
| OWASP LLM01 | Prompt injection | Test prompts. | [Promptfoo](https://github.com/promptfoo/promptfoo) |
"""


def risk_page(rows: list[tuple[str, str]]) -> str:
    """A CRA page whose table rows are (reference, activity), each with one tool."""
    body = "\n".join(
        f"| Article {ref} | {activity} | Do it. | [Syft](https://github.com/anchore/syft) |"
        for ref, activity in rows
    )
    return (
        "---\nlinkTitle: Risk\n---\n\n#### CRA Requirements and Open-Source Tooling\n\n"
        "| CRA Reference | Security Activity | CI/CD Implementation | Suggested Open-Source Tools |\n"
        "|---|---|---|---|\n" + body + "\n"
    )


PW4_TITLE = "Reuse Existing, Well-Secured Software When Feasible Instead of Duplicating Functionality"


def pw4_page(description: str) -> str:
    """A PW page whose only practice is PW.4, with the given text before its table."""
    return (
        "---\nlinkTitle: Produce\n---\n\n**PW.4**\n\n" + description + "\n\n"
        "<table style=\"width:100%\">\n"
        "  <tr>\n    <th>Tasks</th>\n    <th>Tools</th>\n  </tr>\n"
        "  <tr>\n    <td>\n      <strong>PW.4.1:</strong>\n      <p>Reuse code.</p>\n    </td>\n"
        "    <td>\n      <p><a href=\"https://example.com/x\">Tool X</a></p>\n    </td>\n  </tr>\n"
        "</table>\n"
    )


def page_for(standard: str, phase: int, rel: str, link_title: str = "Title") -> gi.Page:
    return gi.Page(standard, phase, rel, Path("unused.md"), link_title)


def git(repo: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-C", str(repo), "-c", "commit.gpgsign=false",
         "-c", "user.name=Test", "-c", "user.email=test@example.invalid", *args],
        check=True, capture_output=True,
    )


def write_files(guide: Path, files: dict[str, str]) -> None:
    for rel, text in files.items():
        path = guide / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


def make_guide(root: Path, files: dict[str, str]) -> Path:
    """Create a git-backed fake guide checkout with one commit."""
    guide = root / "guide"
    guide.mkdir()
    git(guide, "init", "-q")
    commit_guide(guide, files)
    return guide


def commit_guide(guide: Path, files: dict[str, str]) -> None:
    write_files(guide, files)
    git(guide, "add", "-A")
    git(guide, "commit", "-q", "--allow-empty", "-m", "change")


class SsdfParserTest(unittest.TestCase):
    def test_tasks_come_from_labels_and_tools_are_deduplicated(self):
        page = page_for("SSDF", 2, "SSDF/Phase 2/ssdf-pw", "Produce")
        rows, tables = gi.parse_ssdf_page(page, SSDF_PAGE)
        self.assertEqual(tables, 1)
        self.assertEqual(len(rows), 1)
        row = rows[0]
        self.assertEqual(row.task_ids, ["PW.1.1", "PW.1.2", "PW.1.3"])
        self.assertEqual(row.reference, "PW.1.1, PW.1.2, PW.1.3")
        self.assertEqual([name for name, _ in row.tools], ["Syft", "Grype"])
        self.assertEqual(row.requirement, "Design Software to Meet Security Requirements")
        self.assertEqual(row.anchor, "")

    def test_moved_task_is_annotated(self):
        page = page_for("SSDF", 2, "SSDF/Phase 2/ssdf-pw", "Produce")
        rows, _ = gi.parse_ssdf_page(page, MOVED_PAGE)
        self.assertEqual(rows[0].reference, "PW.4.3 (Moved to PW.1.3)")

    def test_unlabelled_colon_task_is_counted_and_bare_repeat_is_not(self):
        page = page_for("SSDF", 1, "SSDF/Phase 1/ssdf-rv", "Identify")
        rows, _ = gi.parse_ssdf_page(page, UNLABELLED_PAGE)
        self.assertEqual(rows[0].task_ids, ["RV.1.1", "RV.1.2", "RV.1.3"])
        self.assertEqual(rows[0].reference, "RV.1.1, RV.1.2, RV.1.3")

    def test_unknown_task_without_colon_in_task_cell_raises(self):
        page = page_for("SSDF", 1, "SSDF/Phase 1/ssdf-rv", "Identify")
        with self.assertRaises(gi.InventoryError):
            gi.parse_ssdf_page(page, UNKNOWN_TASK_PAGE)

    def test_task_like_text_in_tool_cell_raises(self):
        page = page_for("SSDF", 1, "SSDF/Phase 1/ssdf-rv", "Identify")
        with self.assertRaises(gi.InventoryError):
            gi.parse_ssdf_page(page, TOOL_CELL_TASK_PAGE)

    def test_ssdf_entities_are_decoded_once(self):
        page = page_for("SSDF", 2, "SSDF/Phase 2/ssdf-pw", "Produce")
        text = SSDF_PAGE.replace("Design Software to Meet Security Requirements</strong>",
                                 "Design &amp; Software &amp;amp; Review</strong>")
        text = text.replace(">Syft</a></p>\n      <p>Requirements", ">Tom &amp;amp; Jerry</a></p>\n      <p>Requirements", 1)
        rows, _ = gi.parse_ssdf_page(page, text)
        self.assertEqual(rows[0].requirement, "Design & Software &amp; Review")
        self.assertIn("Tom &amp; Jerry", [name for name, _ in rows[0].tools])


class MarkdownParserTest(unittest.TestCase):
    def test_cra_rows_parse_and_heading_anchor_is_kept(self):
        page = page_for("CRA", 2, "CRA/Phase 2/SBOM Generation and Management")
        rows, tables = gi.parse_markdown_page(page, CRA_PAGE)
        self.assertEqual(tables, 1)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0].reference, "Annex I, Part II(1)")
        self.assertEqual(rows[0].requirement, "SBOM generation")
        self.assertEqual(rows[0].tools, [("Syft", "https://github.com/anchore/syft"),
                                         ("SPDX", "https://spdx.dev/")])
        self.assertEqual(rows[0].anchor, "cra-requirements-and-open-source-tooling")

    def test_ai_table_parses(self):
        page = page_for("AI", 1, "AI/Phase 1/Agents")
        rows, tables = gi.parse_markdown_page(page, AI_PAGE)
        self.assertEqual(tables, 1)
        self.assertEqual(rows[0].reference, "OWASP LLM01")
        self.assertEqual(rows[0].anchor, "behavioural-requirements-and-open-source-tooling")

    def test_row_with_five_cells_raises(self):
        broken = CRA_PAGE.replace(
            "| Article 31 | SBOM retention | Keep SBOMs. | |",
            "| Article 31 | SBOM retention | Keep SBOMs. | Syft | extra |",
        )
        page = page_for("CRA", 2, "CRA/Phase 2/SBOM Generation and Management")
        with self.assertRaises(gi.InventoryError):
            gi.parse_markdown_page(page, broken)

    def test_unknown_table_header_raises(self):
        page = page_for("CRA", 2, "CRA/Phase 2/SBOM Generation and Management")
        extra = "\n#### Other Things\n\n| Something | Else |\n|---|---|\n| a | b |\n"
        with self.assertRaises(gi.InventoryError):
            gi.parse_markdown_page(page, CRA_PAGE + extra)

    def test_allow_listed_table_is_skipped(self):
        page = page_for("CRA", 3, "CRA/Phase 3/Vulnerability Disclosure and Regulatory Reporting")
        extra = ("\n#### Reporting\n\n| Reporting Requirement | Deadline | Required Action |\n"
                 "|---|---|---|\n| Notify the CSIRT | 24 hours | Report |\n")
        rows, tables = gi.parse_markdown_page(page, CRA_PAGE + extra)
        self.assertEqual(tables, 1)
        self.assertEqual(len(rows), 2)

    def test_markdown_entities_are_decoded_once(self):
        text = CRA_PAGE.replace(
            "| Annex I, Part II(1) | SBOM generation | Generate SBOMs. | [Syft](https://github.com/anchore/syft), [SPDX](https://spdx.dev/) |",
            "| Annex I &amp; II | SBOM &amp;lt; &lt;gen&gt; | Generate SBOMs. | "
            "[Tom &amp; Jerry &lt;x&gt;](https://example.com/a?b=1&amp;c=2) |",
        )
        page = page_for("CRA", 2, "CRA/Phase 2/SBOM Generation and Management")
        rows, _ = gi.parse_markdown_page(page, text)
        self.assertEqual(rows[0].reference, "Annex I & II")
        self.assertEqual(rows[0].requirement, "SBOM &lt; <gen>")
        self.assertEqual(rows[0].tools, [("Tom & Jerry <x>", "https://example.com/a?b=1&c=2")])

    def test_repeated_heading_gets_hugo_style_suffix(self):
        page = page_for("CRA", 2, "CRA/Phase 2/SBOM Generation and Management")
        table = ("| CRA Reference | Security Activity | CI/CD Implementation | Suggested Open-Source Tools |\n"
                 "|---|---|---|---|\n| Article 1 | A | Do. | [Syft](https://example.com/syft) |\n")
        twice = "## Tools\n\n" + table + "\n## Tools\n\n" + table
        rows, _ = gi.parse_markdown_page(page, twice)
        self.assertEqual([row.anchor for row in rows], ["tools", "tools-1"])
        untabled = "## Tools\n\nIntro.\n\n## Tools\n\n" + table
        rows, _ = gi.parse_markdown_page(page, untabled)
        self.assertEqual([row.anchor for row in rows], ["tools-1"])


TABLE_HEADER = "| CRA Reference | Security Activity | CI/CD Implementation | Suggested Open-Source Tools |"
TABLE_ROWS = ["| Article 1 | A | Do. | [Syft](https://example.com/syft) |", "| Article 2 | B | Do. | |"]
# Each style is (header, delimiter row, body rows). All are valid GFM tables.
TABLE_STYLES = {
    "short delimiter cells": (TABLE_HEADER, "|-|-|-|-|", TABLE_ROWS),
    "two-dash delimiter cells": (TABLE_HEADER, "|--|--|--|--|", TABLE_ROWS),
    "indented by three spaces": ("   " + TABLE_HEADER, "   |---|---|---|---|", ["   " + row for row in TABLE_ROWS]),
    "no leading pipe": (
        "CRA Reference | Security Activity | CI/CD Implementation | Suggested Open-Source Tools",
        "--- | --- | --- | ---",
        ["Article 1 | A | Do. | [Syft](https://example.com/syft)", "Article 2 | B | Do. | |"],
    ),
}
UNKNOWN_STYLES = {
    "short delimiter cells": ("| Something | Else |", "|-|-|", ["| a | b |"]),
    "two-dash delimiter cells": ("| Something | Else |", "|--|--|", ["| a | b |"]),
    "one column": ("| Tools |", "|---|", ["| Syft |"]),
    "indented by three spaces": ("   | Something | Else |", "   |---|---|", ["   | a | b |"]),
    "no leading pipe": ("Something | Else", "--- | ---", ["a | b"]),
}


class TableDetectionTest(unittest.TestCase):
    PAGE = page_for("CRA", 2, "CRA/Phase 2/Styles")

    def test_mapping_table_in_each_style_is_parsed(self):
        for style, (header, delimiter, rows) in TABLE_STYLES.items():
            with self.subTest(style=style):
                text = "\n".join(["#### CRA Requirements and Open-Source Tooling", "", header, delimiter, *rows, ""])
                parsed, tables = gi.parse_markdown_page(self.PAGE, text)
                self.assertEqual(tables, 1)
                self.assertEqual([row.reference for row in parsed], ["Article 1", "Article 2"])

    def test_unknown_table_in_each_style_raises(self):
        for style, (header, delimiter, rows) in UNKNOWN_STYLES.items():
            with self.subTest(style=style):
                text = "\n".join([header, delimiter, *rows, ""])
                with self.assertRaisesRegex(gi.InventoryError, "unrecognised header"):
                    gi.parse_markdown_page(self.PAGE, text)

    def test_fenced_headings_and_tables_are_ignored(self):
        table = "\n".join([TABLE_HEADER, "|---|---|---|---|", TABLE_ROWS[0], ""])
        text = "## Foo\n\n```\n## Foo\n```\n\n## Foo\n\n" + table
        rows, _ = gi.parse_markdown_page(self.PAGE, text)
        self.assertEqual([row.anchor for row in rows], ["foo-1"])

    def test_fence_closes_only_with_a_fence_at_least_as_long(self):
        table = "\n".join([TABLE_HEADER, "|---|---|---|---|", TABLE_ROWS[0], ""])
        text = "````\n```\n## Bar\n```\n````\n\n## Bar\n\n" + table
        rows, _ = gi.parse_markdown_page(self.PAGE, text)
        self.assertEqual([row.anchor for row in rows], ["bar"])

    def test_table_inside_tilde_fence_is_not_a_table(self):
        text = "~~~\n| Something | Else |\n|---|---|\n~~~\n"
        self.assertEqual(gi.parse_markdown_page(self.PAGE, text), ([], 0))

    def test_entity_in_tool_name_does_not_break_link_parsing(self):
        text = "\n".join([TABLE_HEADER, "|---|---|---|---|",
                         "| Article 1 | A | Do. | [S &#93;x](https://example.org/) |", ""])
        rows, _ = gi.parse_markdown_page(self.PAGE, text)
        self.assertEqual(rows[0].tools, [("S ]x", "https://example.org/")])
        index_text, _ = gi.render_tools(rows)
        self.assertIn("[S \\]x](https://example.org/)", index_text)


class BuildTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def guide_with(self, files: dict[str, str]) -> Path:
        return make_guide(self.root, {f"content/en/docs/{k}": v for k, v in files.items()})

    def test_empty_tools_render_none_mapped_and_count_in_summary(self):
        guide = self.guide_with({
            "CRA/Phase 2/SBOM Generation and Management/_index.md": CRA_PAGE,
            "CRA/Phase 1/Compliance Evidence Summary/_index.md": "---\nlinkTitle: Evidence\n---\n\n## Summary\n",
        })
        result = gi.build(guide, [])
        self.assertIn("| None mapped |", result.blocks["cra"])
        self.assertIn("| Total | 2 | 1 | 2 | 0 | 1 |", result.blocks["summary"])
        self.assertIn("| CRA | 2 | 1 | 2 | n/a | 1 |", result.blocks["summary"])
        self.assertIn("Listed in this section without a mapping table", result.blocks["cra"])

    def test_guide_version_does_not_claim_a_live_match(self):
        guide = self.guide_with({"CRA/Phase 2/SBOM Generation and Management/_index.md": CRA_PAGE})
        self.assertNotIn("matched", gi.build(guide, []).blocks["guide-version"])

    def test_guide_version_carries_attribution(self):
        guide = self.guide_with({"CRA/Phase 2/SBOM Generation and Management/_index.md": CRA_PAGE})
        result = gi.build(guide, [])
        block = result.blocks["guide-version"]
        commit = result.info.commit
        self.assertIn("https://creativecommons.org/licenses/by/4.0/", block)
        self.assertIn("CI/CD Cybersecurity Guide", block)
        self.assertIn("CD Foundation CI/CD Cybersecurity SIG", block)
        self.assertIn(f"{gi.GUIDE_REPO}/blob/{commit}/LICENSE", block)
        self.assertIn(f"{gi.GUIDE_REPO}/blob/{commit}/CICD-Cybersecurity%20Technical%20Charter%20-%20LF%20Projects%206-18-2026.docx.pdf", block)
        self.assertIn('site footer says "CD Foundation | Apache-2.0 license"', block)
        self.assertIn("charter's CC BY 4.0 statement", block)
        self.assertIn("provided as-is, without warranty", block)
        self.assertIn("https://github.com/cdfoundation/Platform-Engineering/blob/main/LICENSE", block)
        self.assertIn("The guide's maintainers have not reviewed or endorsed this page.", block)
        self.assertIn("Changes", block)
        self.assertIn("restated as one table per chapter", block)
        self.assertIn("The CI/CD Implementation column, SSDF task text, per-tool descriptions, "
                      "and the platform and language labels that group SSDF tool links are omitted.", block)
        self.assertIn("whitespace normalised and duplicate names within a row merged", block)
        self.assertIn("Links are listed once, in the Tools index, rather than in each row.", block)
        self.assertIn("Row IDs, phase names, the Tools index, source links", block)
        self.assertIn("the title taken from another phase for an SSDF row whose practice has no marked-up title "
                      "in its own phase", block)
        self.assertIn('the title placeholder "PW.4 (title not marked up in the guide)" used when no such title applies',
                      block)
        self.assertIn('the "Listed in this section without a mapping table" note under the CRA table', block)

    def test_page_without_table_fails_loudly(self):
        guide = self.guide_with({"AI/Phase 1/Agents/_index.md": "---\nlinkTitle: A\n---\n\nNo table.\n"})
        with self.assertRaises(gi.InventoryError):
            gi.build(guide, [])

    def test_untitled_practice_takes_the_title_its_description_starts_with(self):
        guide = self.guide_with({
            "SSDF/Phase 1/ssdf-pw/_index.md": pw4_page(f"{PW4_TITLE}Lower the costs of development."),
            "SSDF/Phase 2/ssdf-pw/_index.md": pw4_page(f"<p><strong>{PW4_TITLE} :</strong> Lower the costs.</p>"),
        })
        rows = {row.row_id: row for row in gi.build(guide, []).rows}
        self.assertEqual(rows["SSDF-1-PW.4"].requirement, PW4_TITLE)
        self.assertEqual(rows["SSDF-2-PW.4"].requirement, PW4_TITLE)

    def test_untitled_practice_keeps_placeholder_when_no_other_phase_has_a_title(self):
        guide = self.guide_with({"SSDF/Phase 1/ssdf-pw/_index.md": pw4_page("Lower the costs of development.")})
        rows = {row.row_id: row for row in gi.build(guide, []).rows}
        self.assertEqual(rows["SSDF-1-PW.4"].requirement, "PW.4 (title not marked up in the guide)")

    def test_untitled_practice_keeps_placeholder_when_description_does_not_start_with_the_title(self):
        guide = self.guide_with({
            "SSDF/Phase 1/ssdf-pw/_index.md": pw4_page(f"Lower the costs. {PW4_TITLE}"),
            "SSDF/Phase 2/ssdf-pw/_index.md": pw4_page(f"<p><strong>{PW4_TITLE} :</strong> Lower the costs.</p>"),
        })
        rows = {row.row_id: row for row in gi.build(guide, []).rows}
        self.assertEqual(rows["SSDF-1-PW.4"].requirement, "PW.4 (title not marked up in the guide)")
        self.assertEqual(rows["SSDF-2-PW.4"].requirement, PW4_TITLE)


class UrlTest(unittest.TestCase):
    def test_cra_page_url_and_heading_anchor(self):
        page = page_for("CRA", 2, "CRA/Phase 2/SBOM Generation and Management")
        self.assertEqual(
            page.url + "#" + gi.github_slug("CRA Requirements and Open-Source Tooling"),
            "https://cybersecurity.cd.foundation/docs/cra/phase-2/sbom-generation-and-management/"
            "#cra-requirements-and-open-source-tooling",
        )

    def test_practice_heading_anchor_drops_dots(self):
        self.assertEqual(gi.github_slug("PO.2 Implement Roles and Responsibilities"),
                         "po2-implement-roles-and-responsibilities")

    def test_unsafe_url_is_refused(self):
        with self.assertRaises(gi.InventoryError):
            gi.md_url("javascript:alert(1)")

    def test_markdown_metacharacters_are_escaped(self):
        self.assertEqual(gi.md_escape("A|B [x] <y>"), "A\\|B \\[x\\] \\<y\\>")


class EscapeTest(unittest.TestCase):
    def test_hugo_shortcodes_are_neutralised(self):
        self.assertEqual(gi.md_escape("{{% foo %}}"), "&#123;&#123;% foo %&#125;&#125;")
        self.assertEqual(gi.md_escape("{{< foo >}}"), "&#123;&#123;\\< foo \\>&#125;&#125;")

    def test_ampersand_is_escaped_and_not_decoded(self):
        self.assertEqual(gi.md_escape("Q&A"), "Q&amp;A")
        self.assertEqual(gi.md_escape("a&lt;b"), "a&amp;lt;b")

    def test_strikethrough_and_bare_urls_in_text_are_neutralised(self):
        self.assertEqual(gi.md_escape("~~x~~"), "\\~\\~x\\~\\~")
        self.assertEqual(gi.md_escape("https://evil.example/x"), "https&#58;//evil.example/x")
        self.assertEqual(gi.md_escape("http://evil.example/x"), "http&#58;//evil.example/x")
        self.assertEqual(gi.md_escape("www.evil.example"), "www&#46;evil.example")
        # Link targets keep their scheme; only text is neutralised.
        self.assertEqual(gi.md_url("https://evil.example/x"), "https://evil.example/x")

    def test_url_ampersand_and_braces_are_escaped(self):
        self.assertEqual(gi.md_url("https://example.com/a?b=1&c={x}"),
                         "https://example.com/a?b=1&amp;c=&#123;x&#125;")

    def test_tools_index_escapes_names(self):
        row = gi.Row("CRA", 2, page_for("CRA", 2, "CRA/Phase 2/X"), "Article 1", "A",
                     [("{{< x >}}", "https://example.com/x")], row_id="CRA-2-01")
        text, _ = gi.render_tools([row])
        self.assertIn("[&#123;&#123;\\< x \\>&#125;&#125;](https://example.com/x)", text)


class GuideCheckoutTest(unittest.TestCase):
    CRA_DIR = "content/en/docs/CRA/Phase 2"

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.guide = make_guide(self.root, {f"{self.CRA_DIR}/SBOM Generation and Management/_index.md": CRA_PAGE})

    def tearDown(self):
        self._tmp.cleanup()

    def test_uncommitted_edit_is_refused(self):
        (self.guide / self.CRA_DIR / "SBOM Generation and Management/_index.md").write_text(
            CRA_PAGE + "\nEdited.\n", encoding="utf-8")
        with self.assertRaisesRegex(gi.InventoryError, "uncommitted"):
            gi.build(self.guide, [])

    def test_untracked_file_is_refused(self):
        write_files(self.guide, {f"{self.CRA_DIR}/Stray.md": "stray\n"})
        with self.assertRaisesRegex(gi.InventoryError, "uncommitted"):
            gi.build(self.guide, [])

    def test_symlinked_directory_is_refused(self):
        link = self.guide / self.CRA_DIR / "Linked"
        os.symlink(self.guide / self.CRA_DIR / "SBOM Generation and Management", link)
        git(self.guide, "add", "-A")
        git(self.guide, "commit", "-q", "-m", "add link")
        with self.assertRaisesRegex(gi.InventoryError, "symlink"):
            gi.build(self.guide, [])

    def test_symlinked_content_directory_is_refused(self):
        (self.guide / "content").rename(self.root / "store")
        os.symlink(self.root / "store", self.guide / "content")
        git(self.guide, "add", "-A")
        git(self.guide, "commit", "-q", "-m", "link content")
        with self.assertRaisesRegex(gi.InventoryError, "symlink"):
            gi.build(self.guide, [])

    def test_symlinked_docs_root_component_is_refused(self):
        (self.guide / "content" / "en").rename(self.root / "store")
        os.symlink(self.root / "store", self.guide / "content" / "en")
        git(self.guide, "add", "-A")
        git(self.guide, "commit", "-q", "-m", "link en")
        with self.assertRaisesRegex(gi.InventoryError, "symlink"):
            gi.build(self.guide, [])

    def test_symlinked_guide_checkout_is_allowed(self):
        link = self.root / "guide-link"
        os.symlink(self.guide, link)
        self.assertEqual(gi.build(link, []).pages["CRA"], 1)

    def test_unexpected_phase_directory_is_refused(self):
        commit_guide(self.guide, {"content/en/docs/CRA/Phase 4/Extra/_index.md": CRA_PAGE})
        with self.assertRaisesRegex(gi.InventoryError, "Phase 4"):
            gi.build(self.guide, [])


class WriteTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.guide = make_guide(self.root, {
            "content/en/docs/CRA/Phase 2/SBOM Generation and Management/_index.md": CRA_PAGE})
        self.page = self.root / "inventory.md"
        self.page.write_text(PAGE_SKELETON, encoding="utf-8")
        self.ledger = self.root / "ids.json"

    def tearDown(self):
        self._tmp.cleanup()

    def sync(self) -> int:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return gi.main(["--guide", str(self.guide), "--page", str(self.page), "--ledger", str(self.ledger)])

    def test_successful_write_leaves_no_temporary_files(self):
        self.assertEqual(self.sync(), 0)
        self.assertEqual(sorted(p.name for p in self.root.iterdir()), ["guide", "ids.json", "inventory.md"])

    @unittest.skipIf(os.name == "nt", "POSIX file modes only")
    def test_new_file_gets_normal_permissions(self):
        self.assertEqual(self.sync(), 0)
        self.assertEqual(self.ledger.stat().st_mode & 0o777, 0o644)

    def test_failed_temp_write_leaves_no_temporary_file(self):
        before = self.page.read_bytes()
        with mock.patch("guide_inventory.os.fdopen", side_effect=OSError("disk full")):
            with self.assertRaises(OSError):
                self.sync()
        self.assertEqual(self.page.read_bytes(), before)
        self.assertEqual(sorted(p.name for p in self.root.iterdir()), ["guide", "inventory.md"])

    def test_failed_replace_leaves_no_partial_files(self):
        before = self.page.read_bytes()
        with mock.patch("guide_inventory.os.replace", side_effect=OSError("disk full")):
            with self.assertRaises(OSError):
                self.sync()
        self.assertEqual(self.page.read_bytes(), before)
        self.assertEqual(sorted(p.name for p in self.root.iterdir()), ["guide", "inventory.md"])


class CheckTest(unittest.TestCase):
    CRA_FILE = "CRA/Phase 2/SBOM Generation and Management/_index.md"

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.guide = make_guide(self.root, {f"content/en/docs/{self.CRA_FILE}": CRA_PAGE})
        self.page = self.root / "inventory.md"
        self.page.write_text(PAGE_SKELETON, encoding="utf-8")
        self.ledger = self.root / "ids.json"

    def tearDown(self):
        self._tmp.cleanup()

    def run_main(self, *args: str) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = gi.main([*args, "--page", str(self.page), "--ledger", str(self.ledger)])
        return code, out.getvalue()

    def update(self) -> None:
        self.assertEqual(self.run_main("--guide", str(self.guide))[0], 0)

    def check(self) -> tuple[int, str]:
        return self.run_main("--check", "--guide", str(self.guide))

    def test_check_passes_after_update(self):
        self.update()
        self.assertEqual(self.check()[0], 0)

    def test_deleted_row_is_reported_by_its_original_id(self):
        self.update()
        lines = self.page.read_text(encoding="utf-8").splitlines(keepends=True)
        # CRA-2-02 is the row with no mapped tool, so only the cra block changes.
        kept = [line for line in lines if not line.startswith("| CRA-2-02 ")]
        self.assertEqual(len(kept), len(lines) - 1)
        self.page.write_text("".join(kept), encoding="utf-8")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("generated block 'cra' differs from the guide", out)
        self.assertIn("  missing row IDs: CRA-2-02", out.splitlines())

    def test_forged_id_fails(self):
        self.update()
        text = self.page.read_text(encoding="utf-8").replace("| CRA-2-01 |", "| CRA-2-09 |", 1)
        self.page.write_text(text, encoding="utf-8")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("  missing row IDs: CRA-2-01", out.splitlines())
        self.assertIn("  extra row IDs: CRA-2-09", out.splitlines())

    def test_restore_after_hand_deletion_gets_original_id(self):
        self.update()
        lines = self.page.read_text(encoding="utf-8").splitlines(keepends=True)
        self.page.write_text("".join(l for l in lines if not l.startswith("| CRA-2-02 ")), encoding="utf-8")
        self.update()
        self.assertIn("| CRA-2-02 |", self.page.read_text(encoding="utf-8"))
        self.assertEqual(self.check()[0], 0)

    def test_check_does_not_write_the_ledger(self):
        self.update()
        before = self.ledger.read_bytes()
        self.ledger.write_bytes(before.replace(b"SBOM generation", b"SBOM generation!", 1))
        tampered = self.ledger.read_bytes()
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("ID ledger is out of date", out)
        self.assertEqual(self.ledger.read_bytes(), tampered)

    def test_missing_ledger_fails(self):
        self.update()
        self.ledger.unlink()
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("ID ledger is missing", out)

    def test_check_fails_on_commit_mismatch(self):
        self.update()
        git(self.guide, "commit", "-q", "--allow-empty", "-m", "later")
        code, out = self.check()
        self.assertNotEqual(code, 0)
        self.assertIn("commit mismatch", out)

    def test_check_fails_on_commit_date_mismatch(self):
        self.update()
        text = self.page.read_text(encoding="utf-8")
        date = gi.front_matter_value(text, "guide_commit_date")
        self.page.write_text(text.replace(f'guide_commit_date: "{date}"', 'guide_commit_date: "1999-01-01"', 1),
                             encoding="utf-8")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("commit date mismatch", out)


class ResyncTest(unittest.TestCase):
    RISK = "CRA/Phase 1/Risk/_index.md"

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.guide = make_guide(self.root, {f"content/en/docs/{self.RISK}": risk_page(
            [("1", "A"), ("2", "B"), ("3", "C")])})
        self.page = self.root / "inventory.md"
        self.page.write_text(PAGE_SKELETON, encoding="utf-8")
        self.ledger = self.root / "ids.json"

    def tearDown(self):
        self._tmp.cleanup()

    def sync(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(gi.main(["--guide", str(self.guide), "--page", str(self.page),
                                      "--ledger", str(self.ledger)]), 0)

    def ids_on_page(self) -> list[str]:
        return [line.split(" | ")[0][2:] for line in self.page.read_text(encoding="utf-8").splitlines()
                if line.startswith("| CRA-")]

    def test_removed_id_is_never_reused(self):
        self.sync()
        self.assertEqual(self.ids_on_page(), ["CRA-1-01", "CRA-1-02", "CRA-1-03"])
        commit_guide(self.guide, {f"content/en/docs/{self.RISK}": risk_page([("1", "A"), ("2", "B")])})
        self.sync()
        self.assertEqual(self.ids_on_page(), ["CRA-1-01", "CRA-1-02"])
        commit_guide(self.guide, {f"content/en/docs/{self.RISK}": risk_page(
            [("1", "A"), ("2", "B"), ("4", "D")])})
        self.sync()
        self.assertEqual(self.ids_on_page(), ["CRA-1-01", "CRA-1-02", "CRA-1-04"])
        retired = {e["id"]: e["retired"] for e in gi.load_ledger(self.ledger)}
        self.assertEqual(retired, {"CRA-1-01": False, "CRA-1-02": False, "CRA-1-03": True, "CRA-1-04": False})


class LedgerRuleTest(unittest.TestCase):
    RISK = "CRA/Phase 1/Risk/_index.md"

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.guide = make_guide(self.root, {f"content/en/docs/{self.RISK}": risk_page(
            [("1", "A"), ("2", "B")])})
        self.page = self.root / "inventory.md"
        self.page.write_text(PAGE_SKELETON, encoding="utf-8")
        self.ledger = self.root / "ids.json"

    def tearDown(self):
        self._tmp.cleanup()

    def sync(self, *extra: str) -> int:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return gi.main(["--guide", str(self.guide), "--page", str(self.page),
                            "--ledger", str(self.ledger), *extra])

    def change(self, rows: list[tuple[str, str]]) -> None:
        commit_guide(self.guide, {f"content/en/docs/{self.RISK}": risk_page(rows)})

    def ids_on_page(self) -> list[str]:
        return [line.split(" | ")[0][2:] for line in self.page.read_text(encoding="utf-8").splitlines()
                if line.startswith("| CRA-")]

    def entries(self) -> dict[str, dict]:
        return {e["id"]: e for e in gi.load_ledger(self.ledger)}

    def test_reference_edit_keeps_the_id(self):
        self.assertEqual(self.sync(), 0)
        self.assertEqual(self.ids_on_page(), ["CRA-1-01", "CRA-1-02"])
        self.change([("1(a)", "A"), ("2", "B")])
        self.assertEqual(self.sync(), 0)
        self.assertEqual(self.ids_on_page(), ["CRA-1-01", "CRA-1-02"])
        self.assertEqual(self.entries()["CRA-1-01"]["reference"], "Article 1(a)")
        self.assertFalse(self.entries()["CRA-1-01"]["retired"])
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(gi.main(["--check", "--guide", str(self.guide), "--page", str(self.page),
                                      "--ledger", str(self.ledger)]), 0)

    def test_retired_id_returns_for_same_page_and_activity(self):
        self.assertEqual(self.sync(), 0)
        self.change([("2", "B")])
        self.assertEqual(self.sync(), 0)
        self.assertTrue(self.entries()["CRA-1-01"]["retired"])
        self.change([("2", "B"), ("1(b)", "A")])
        self.assertEqual(self.sync(), 0)
        self.assertEqual(self.ids_on_page(), ["CRA-1-02", "CRA-1-01"])
        self.assertFalse(self.entries()["CRA-1-01"]["retired"])

    def test_reference_edit_gets_a_new_id_when_a_retired_entry_shares_the_activity(self):
        self.change([("1", "A"), ("2", "A")])
        self.assertEqual(self.sync(), 0)
        self.assertEqual(self.ids_on_page(), ["CRA-1-01", "CRA-1-02"])
        self.change([("1", "A")])
        self.assertEqual(self.sync(), 0)
        self.assertEqual(self.ids_on_page(), ["CRA-1-01"])
        self.change([("1a", "A")])
        self.assertEqual(self.sync(), 0)
        self.assertEqual(self.ids_on_page(), ["CRA-1-03"])
        self.assertEqual({e["id"]: e["retired"] for e in gi.load_ledger(self.ledger)},
                         {"CRA-1-01": True, "CRA-1-02": True, "CRA-1-03": False})

    def test_ambiguous_duplicates_never_reuse_an_id(self):
        self.change([("1", "A"), ("2", "A")])
        self.assertEqual(self.sync(), 0)
        self.assertEqual(self.ids_on_page(), ["CRA-1-01", "CRA-1-02"])
        self.change([("3", "A"), ("4", "A")])
        self.assertEqual(self.sync(), 0)
        self.assertEqual(self.ids_on_page(), ["CRA-1-03", "CRA-1-04"])
        self.assertTrue(self.entries()["CRA-1-01"]["retired"])
        self.assertTrue(self.entries()["CRA-1-02"]["retired"])

    def test_missing_ledger_with_page_ids_refuses_to_renumber(self):
        self.assertEqual(self.sync(), 0)
        before = self.page.read_bytes()
        self.ledger.unlink()
        self.assertEqual(self.sync(), 1)
        self.assertFalse(self.ledger.exists())
        self.assertEqual(self.page.read_bytes(), before)

    def test_mistyped_ledger_path_refuses_to_renumber(self):
        self.assertEqual(self.sync(), 0)
        self.ledger = self.root / "typo.json"
        self.assertEqual(self.sync(), 1)
        self.assertFalse(self.ledger.exists())

    def test_init_ledger_is_the_explicit_way_to_start_again(self):
        self.assertEqual(self.sync(), 0)
        self.ledger.unlink()
        self.assertEqual(self.sync("--init-ledger"), 0)
        self.assertTrue(self.ledger.exists())

    def test_check_tells_the_user_to_restore_the_ledger(self):
        self.assertEqual(self.sync(), 0)
        self.ledger.unlink()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = gi.main(["--check", "--guide", str(self.guide), "--page", str(self.page),
                            "--ledger", str(self.ledger)])
        self.assertEqual(code, 1)
        self.assertIn("Restore it from git", out.getvalue())


class MainTest(unittest.TestCase):
    def test_guide_is_required_for_update(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            gi.main([])

    def test_init_ledger_with_check_is_rejected(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as caught:
            gi.main(["--check", "--init-ledger", "--guide", "x"])
        self.assertEqual(caught.exception.code, 2)


if __name__ == "__main__":
    sys.exit(unittest.main())
