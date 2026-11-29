---
title: "CI/CD Cybersecurity Guide inventory"
description: "Every requirement in the CI/CD Cybersecurity Guide's tool mapping, with the open source tools the guide maps to it and a link to its source."
guide_repository: https://github.com/cdfoundation/CICD-Cybersecurity
guide_commit: "70b21a0b43ea87f5def6d4bb52065bb19ec99eee"
guide_commit_date: "2026-11-24"
---

# CI/CD Cybersecurity Guide inventory

## Purpose

This page lists every requirement in the tool mapping of the [CI/CD Cybersecurity Guide](https://cybersecurity.cd.foundation/). For each requirement it gives the standard, the requirement, the open source tools the guide maps to it, and a link to the guide section. It is part of [issue 17](https://github.com/cdfoundation/Platform-Engineering/issues/17), under [issue 16](https://github.com/cdfoundation/Platform-Engineering/issues/16). [Issue 18](https://github.com/cdfoundation/Platform-Engineering/issues/18) can refer to rows by their IDs. This page restates the guide and does not change it.

## Guide version and licence

<!-- BEGIN GENERATED: guide-version -->
- Commit: `70b21a0b43ea87f5def6d4bb52065bb19ec99eee`, committed 2026-11-24 (UTC).
- [Source tree at this commit](https://github.com/cdfoundation/CICD-Cybersecurity/tree/70b21a0b43ea87f5def6d4bb52065bb19ec99eee).
- Source links point to the [live guide](https://cybersecurity.cd.foundation/), which may be newer than this commit.
- Adapted from the [CI/CD Cybersecurity Guide](https://cybersecurity.cd.foundation/) by the CD Foundation CI/CD Cybersecurity SIG and its contributors, at the commit above.
- Licence: the guide's charter makes its documentation available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) ([charter at this commit](https://github.com/cdfoundation/CICD-Cybersecurity/blob/70b21a0b43ea87f5def6d4bb52065bb19ec99eee/CICD-Cybersecurity%20Technical%20Charter%20-%20LF%20Projects%206-18-2026.docx.pdf)); its repository is licensed [Apache-2.0](https://github.com/cdfoundation/CICD-Cybersecurity/blob/70b21a0b43ea87f5def6d4bb52065bb19ec99eee/LICENSE). The guide's site footer says "CD Foundation | Apache-2.0 license", which differs from the charter's CC BY 4.0 statement for documentation.
- Warranty: the restated content is provided as-is, without warranty of any kind.
- Changes: the guide's mapping tables are restated as one table per chapter, with SSDF rows per practice. The CI/CD Implementation column, SSDF task text, per-tool descriptions, and the platform and language labels that group SSDF tool links are omitted.
- Tool names are copied as the guide writes them, with whitespace normalised and duplicate names within a row merged. Links are listed once, in the Tools index, rather than in each row.
- Row IDs, phase names, the Tools index, source links, the "None mapped" placeholder, the title taken from another phase for an SSDF row whose practice has no marked-up title in its own phase, the title placeholder "PW.4 (title not marked up in the guide)" used when no such title applies, the annotations on SSDF rows (such as "(Moved to ...)"), and the "Listed in this section without a mapping table" note under the CRA table are additions. The guide's maintainers have not reviewed or endorsed this page.
- This page's own text is licensed under this repository's [Apache-2.0 licence](https://github.com/cdfoundation/Platform-Engineering/blob/main/LICENSE).
<!-- END GENERATED: guide-version -->

## How to read this page

- Each table covers one standard. In the NIST SSDF table a row is one practice in one phase, and its task IDs are listed in the Reference column. In the EU Cyber Resilience Act and AI security tables a row is one row of the guide's table.
- Row IDs: `SSDF-<phase>-<practice>`, for example `SSDF-2-PW.4`, come from the phase and practice. `CRA-<phase>-<NN>` and `AI-<phase>-<NN>` come from the ID ledger in `scripts/guide_inventory_ids.json`. A CRA or AI row keeps its ID in these cases. (1) Its standard, page directory, reference text and security activity text are all unchanged, and it is the same occurrence of that pair on its page (the first, second and so on). (2) Its page directory and security activity text are unchanged, its reference text has changed, it is the only row with that activity on its page that does not match a ledger entry exactly, and exactly one ledger entry with that activity on its page is not matched exactly by any row (retired entries count); the row takes that entry's ID and the ledger records the new reference. A renamed activity or a moved page gets a new ID. A row removed from the guide keeps its ID in the ledger, marked retired. If a row with the same page and activity comes back, it gets its old ID back when it is the only such row that does not match a ledger entry exactly, and its old entry is the only such ledger entry that no row matches exactly. An ID is never given to a row with a different page or activity, and new IDs are numbered above every ID in the ledger.
- Two tables are deliberately left out because they are not mapping tables: the Reporting Requirement, Deadline and Required Action table on CRA Phase 3 Vulnerability Disclosure and Regulatory Reporting, and the Security Consideration table on AI Phase 3 Continuous AI Vulnerability Management.
- Phases: 1 is Code and Prebuild, 2 is Build and Deploy, and 3 is Post Deployment.
- `None mapped` in the Mapped tools column means the guide names no tool for that row.
- Tool names are as the guide writes them, with whitespace normalised and duplicate names within a row merged. The guide does not always spell a tool the same way each time, so the Tools index lists each spelling separately. Where the guide groups SSDF tool links under a platform label (for example GitHub or GitLab), the label is not repeated.
- Source links go to the published guide, at the section heading where the guide has one and to the page otherwise.
- The Standard column names the guide chapter. For AI rows the framework is named in Reference as the guide writes it: NIST SSDF, NIST AI RMF, NIST CSF, NIST SP, or OWASP LLM01 to LLM08 and LLM10.
- SSDF rows are per practice. Because the guide's SSDF tool cells do not show which tool belongs to which task ([guide issue 73](https://github.com/cdfoundation/CICD-Cybersecurity/issues/73)), the page keeps one row per practice.
- SSDF source links point to the page where the guide has no per-practice heading ([guide issue 97](https://github.com/cdfoundation/CICD-Cybersecurity/issues/97)).

## Summary

<!-- BEGIN GENERATED: summary -->
| Standard | Pages | Tables | Rows | Tasks | Rows with no tool |
| --- | --- | --- | --- | --- | --- |
| SSDF | 12 | 56 | 56 | 122 | 0 |
| CRA | 13 | 12 | 73 | n/a | 0 |
| AI | 15 | 16 | 139 | n/a | 0 |
| Total | 40 | 84 | 268 | 122 | 0 |

SSDF task IDs: 43 distinct, 122 (phase, task) pairs. Distinct tool-name strings: 381.
<!-- END GENERATED: summary -->

## NIST SSDF

<!-- BEGIN GENERATED: ssdf -->
| ID | Standard | Phase | Reference | Requirement | Mapped tools | Source |
| --- | --- | --- | --- | --- | --- | --- |
| SSDF-1-PO.2 | SSDF | Phase 1 (Code and Prebuild) | PO.2.1 | Implement Roles and Responsibilities | GitHub CODEOWNERS, GitLab CODEOWNERS | [Prepare the Organization (PO), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-po/#po2-implement-roles-and-responsibilities) |
| SSDF-1-PO.3 | SSDF | Phase 1 (Code and Prebuild) | PO.3.1, PO.3.2, PO.3.3 | Implement Supporting Toolchains | Backstage Software Templates, Konflux-ci software factory for Tekton, in-toto, CDF CDEvents, Jenkins Jenkinsfile, GitHub Actions (.github/workflows), GitLab CI/CD (.gitlab-ci.yml), Spinnaker Dinghy, Argo CD, Tekton Pipelines-as-Code, OpenTofu, Konflux-ci, pylock.toml, uv, conda-lock, pip freeze, package-lock.json, npm ci, yarn.lock, Maven, Gradle, NuGet lock files, DotNet.ReproducibleBuilds, Bazel, Cargo, Go reproducible builds, PHP Composer, SLSA Framework, GitHub Issues, GitLab work tracking, Bugzilla, Redmine, Mantis Bug Tracker, Trac, in-toto framework | [Prepare the Organization (PO), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-po/#po3-implement-supporting-toolchains) |
| SSDF-1-PO.4 | SSDF | Phase 1 (Code and Prebuild) | PO.4.1, PO.4.2, PO.4.3 | Define and Use Criteria for Software Security Checks | GitHub Issue Templates, GitLab Description Templates, Audit Logs, Roles in an Organization, GitHub Repository Roles, Roles and Permissions | [Prepare the Organization (PO), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-po/#po4-define-and-use-criteria-for-software-security-checks) |
| SSDF-1-PO.5 | SSDF | Phase 1 (Code and Prebuild) | PO.5.1 | Implement and Maintain Secure Environments for Software Development | Requiring multifactor authentication, Requiring signed commits, Requiring code change approvals and protecting the main branch, Requiring signed commits via push rules, Requiring code change approvals by protecting the main branch | [Prepare the Organization (PO), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-po/#po5-implement-and-maintain-secure-environments-for-software-development) |
| SSDF-1-PS.1 | SSDF | Phase 1 (Code and Prebuild) | PS.1.1 | Protect All Forms of Code from Unauthorized Access and Tampering | GitHub, GitLab, Bitbucket, SourceForge, Subversion, Git, GitBucket, Gitea, gittuf, GitHub Signing Commits, Sigstore, Github CODEOWNERS, GitHub Code Review, Gitlab CODEOWNERS, Gitlab Code Review Guidelines | [Protect the Software (PS), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-ps/#ps1-protect-all-forms-of-code-from-unauthorized-access-and-tampering) |
| SSDF-1-PS.2 | SSDF | Phase 1 (Code and Prebuild) | PS.2.1 | Provide a Mechanism for Verifying Software Release Integrity | Apache Infrastructure Signing Releases, OpenPGP, The GNU Privacy Guard, Let's Encrypt, EJBCA Community, Dogtag Certificate System, OpenXPKI, Step-CA | [Protect the Software (PS), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-ps/#ps2-provide-a-mechanism-for-verifying-software-release-integrity) |
| SSDF-1-PS.3 | SSDF | Phase 1 (Code and Prebuild) | PS.3.1, PS.3.2 | Archive and Protect Each Software Release | Access Permissions on GitHub, GitLab Roles and Permissions, GitHub Repository Roles for an Organization, Ortelius, AI SBOM Generator, CycloneDX, Software Identification (SWID) Tagging Tools and Utilities, SPDX, bomctl, OWASP Dependency-Check, Dependency-Track, Clair, Grype, Protobom, Syft, Hoppr, Tern, Trivy, aoss-verifier, Sigstore, TLSNotary Protocol, GitHub Actions, GitLab CI/CD, Jenkins, Updatecli, Renovate | [Protect the Software (PS), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-ps/#ps3-archive-and-protect-each-software-release) |
| SSDF-1-PW.1 | SSDF | Phase 1 (Code and Prebuild) | PW.1.1, PW.1.2, PW.1.3 | Design Software to Meet Security Requirements and Mitigate Security Risks | OWASP Threat Dragon, OWASP Amass, CAIRIS, Threagile, Open-Needs, rmtoo, OpenRMF® OSS | [Produce Well-Secured Software (PW), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-pw/) |
| SSDF-1-PW.2 | SSDF | Phase 1 (Code and Prebuild) | PW.2.1 | Review the Software Design to Verify Compliance with Security Requirements and Risk Information | OWASP Dependency-Check, Dependabot, OpenRMF, ESLint, LGTM, Grype, Clair, Trivy, Checkov, Terrascan, Gerrit | [Produce Well-Secured Software (PW), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-pw/) |
| SSDF-1-PW.4 | SSDF | Phase 1 (Code and Prebuild) | PW.4.1, PW.4.2, PW.4.3 (Moved to PW.4.4), PW.4.4 | Reuse Existing, Well-Secured Software When Feasible Instead of Duplicating Functionality | CycloneDX, SPDX, ArtifactHub, JFrog Artifactory OSS, Sonatype Nexus OSS, Harbor, GitLab Signing, GitHub CodeQL, AquaSec Trivy, Dependabot, Allstar, OWASP SAMM, OWASP ASVS, OWASP Defectdojo, OWASP Dependency-Check, Git, Gitea, GitLab (Community Edition), Visual Studio Code, Eclipse, IntelliJ IDEA (Community Edition), JUnit, NUnit, Pytest, Selenium, Playwright, OWASP ZAP, TestNG, Cucumber, Aqua Trivy, Clair, Grype, Bandit for Python, Semgrep, Brakeman, Gitleaks, TruffleHog, Sigstore, OSS Review Toolkit (ORT), FOSSA (Community Edition), ScanCode Toolkit, Tern, Open Policy Agent (OPA) | [Produce Well-Secured Software (PW), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-pw/) |
| SSDF-1-PW.5 | SSDF | Phase 1 (Code and Prebuild) | PW.5.1 | Create Source Code by Adhering to Secure Coding Practices | Semgrep, Bandit for Python, FindBugs, SpotBugs, SonarQube, OWASP ZAP, Arachni, OWASP Dependency-Check | [Produce Well-Secured Software (PW), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-pw/) |
| SSDF-1-PW.6 | SSDF | Phase 1 (Code and Prebuild) | PW.6.1, PW.6.2 | Configure the Compilation, Interpreter, and Build Processes to Improve Executable Security | Sigstore Cosign, GnuPG (GPG), OSS Review Toolkit (ORT), Meson, Tern, ScanCode Toolkit, Grype, Syft | [Produce Well-Secured Software (PW), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-pw/) |
| SSDF-1-PW.7 | SSDF | Phase 1 (Code and Prebuild) | PW.7.1, PW.7.2 | Review and/or Analyze Human-Readable Code to Identify Vulnerabilities and Verify Compliance with Security Requirements | OWASP Dependency-Check, OWASP ZAP, SonarQube, Retire.js, Fossa Community Edition, Semgrep, Bandit for Python, Checkmarx KICS, Cppcheck for C++, FindSecBugs, GitHub CodeQL, PMD, SpotBugs, Danger JC | [Produce Well-Secured Software (PW), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-pw/) |
| SSDF-1-PW.8 | SSDF | Phase 1 (Code and Prebuild) | PW.8.1, PW.8.2 | Test Executable Code to Identify Vulnerabilities and Verify Compliance with Security Requirements | Semgrep, Bandit (Python), FindSecBugs, Cppcheck, PMD, SpotBugs, GitHub CodeQL, OWASP Dependency-Check, Retire.js, Grype, Syft, Checkmarx KICS, Gitleaks, TruffleHog | [Produce Well-Secured Software (PW), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-pw/) |
| SSDF-1-PW.9 | SSDF | Phase 1 (Code and Prebuild) | PW.9.1, PW.9.2 | Configure Software to Have Secure Settings by Default | KICS (Checkmarx), Open Policy Agent (OPA), Yamllint | [Produce Well-Secured Software (PW), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-pw/) |
| SSDF-1-RV.1 | SSDF | Phase 1 (Code and Prebuild) | RV.1.1, RV.1.2, RV.1.3 | Identify and Confirm Vulnerabilities on an Ongoing Basis | OSV-Scanner, Ortelius Evidence Store, Semgrep, OWASP Dependency Check, Trivy, Syft, Grype, SonarQube Community, CodeQL, Bandit (Python), Brakeman (Rails), FindSecBugs (Java), Gitleaks, Conftest, Hoppr | [Respond to Vulnerabilities (RV), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-rv/) |
| SSDF-1-RV.2 | SSDF | Phase 1 (Code and Prebuild) | RV.2.1, RV.2.2 | Assess, Prioritize, and Remediate Vulnerabilities | GUAC, Renovate, OWASP DefectDojo, Ortelius Evidence Store, Vulns, Dependency-Track, VEX | [Respond to Vulnerabilities (RV), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-rv/) |
| SSDF-1-RV.3 | SSDF | Phase 1 (Code and Prebuild) | RV.3.1, RV.3.2, RV.3.3, RV.3.4 | Analyze Vulnerabilities to Identify Their Root Causes | SpotBugs, FindSecBugs, Semgrep, OpenSSF Scorecard, Codeql, SonarQube Community, DefectDojo, Dependency-Track, Grype, Syft, Bandit (Python), Brakeman (Rails), pre-commit, Husky, Checkov, tfsec, kics | [Respond to Vulnerabilities (RV), Phase 1](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-rv/) |
| SSDF-2-PO.1 | SSDF | Phase 2 (Build and Deploy) | PO.1.1, PO.1.2 | Define Security Requirements for Software Development | Open Policy Agent, Conftest, InSpec, Kyverno, Checkov, Trivy, Clair, Grype, Sigstore Cosign, Conforma | [Prepare the Organization (PO), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-po/) |
| SSDF-2-PO.2 | SSDF | Phase 2 (Build and Deploy) | PO.2.1, PO.2.2, PO.2.3 | Implement Roles and Responsibilities | Keycloak, Dex, Vault by HashiCorp, Argo CD, Jenkins with Role Strategy Plugin, Tekton Pipelines, Flux CD, Kubernetes RBAC, Gitea, Auditbeat | [Prepare the Organization (PO), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-po/) |
| SSDF-2-PO.3 | SSDF | Phase 2 (Build and Deploy) | PO.3.1, PO.3.2, PO.3.3 | Implement Supporting Toolchains | Sigstore Cosign, SLSA Framework + slsa-verifier, Gitleaks, Argo CD, Trivy, Syft, Hermetic builds with Konflux-ci, Hermeto, Clair, Vault by HashiCorp, Open Policy Agent (OPA), Konflux-ci software factory for Tekton, In-toto framework, Auditbeat | [Prepare the Organization (PO), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-po/) |
| SSDF-2-PO.4 | SSDF | Phase 2 (Build and Deploy) | PO.4.1, PO.4.2 | Define and Use Criteria for Software Security Checks | OWASP Dependency-Check, Semgrep, Bandit (for Python), Trivy, Grype, InSpec, Sigstore Cosign, Open Policy Agent (OPA), DefectDojo | [Prepare the Organization (PO), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-po/) |
| SSDF-2-PO.5 | SSDF | Phase 2 (Build and Deploy) | PO.5.1, PO.5.2 | Implement and Maintain Secure Environments for Software Development | Jenkins Configuration as Code + Role Strategy Plugin, Tekton Pipelines, Argo CD, Vault by HashiCorp, Sigstore Cosign, In-toto, InSpec, SLSA + slsa-verifier, Trivy, Falco, Auditbeat, Kyverno | [Prepare the Organization (PO), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-po/) |
| SSDF-2-PS.1 | SSDF | Phase 2 (Build and Deploy) | PS.1.1 | Protect All Forms of Code from Unauthorized Access and Tampering | cosign Sigstore, Git signed commits/tags, Sigstore Fulcio + Rekor, SLSA provenance (generators + verifier), In-toto, Tekton Chains, Notation (CNCF Notary v2), Nix, Bazel, Grafeas, Harbor, Sigstore Policy Controller, Kyverno, OPA Gatekeeper, Ratify, Connaisseur, Sigstore Cosign | [Protect the Software (PS), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-ps/) |
| SSDF-2-PS.2 | SSDF | Phase 2 (Build and Deploy) | PS.2.1 | Provide a Mechanism for Verifying Software Release Integrity | Cosign Sigstore, Git signed commits/tags, Sigstore Fulcio + Rekor, SLSA provenance (generators + verifier), In-toto, Grafeas, GNU Coreutils / sha256sum, Harbor, Sigstore Policy Controller, Kyverno, OPA Gatekeeper, Ratify, Connaisseur, Notation, Sigstore Cosign | [Protect the Software (PS), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-ps/) |
| SSDF-2-PS.3 | SSDF | Phase 2 (Build and Deploy) | PS.3.1, PS.3.2 | Archive and Protect Each Software Release | Git (Release Tagging), Git LFS, Nexus Repository OSS, JFrog Artifactory OSS, Harbor, OSS Review Toolkit, Sigstore Cosign, Kyverno, OPA Gatekeeper, Ratify, Connaisseur, Backblaze B2 / Rclone (OSS integration), SLSA Provenance, + Rekor, rebuildered, TestifySec | [Protect the Software (PS), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-ps/) |
| SSDF-2-PW.1 | SSDF | Phase 2 (Build and Deploy) | PW.1.1, PW.1.2, PW.1.3 | Design Software to Meet Security Requirements and Mitigate Security Risks | Semgrep, Trivy, Zap (Zed Attack Proxy), Syft, OWASP Dependency-Track, Grype, Nix, GNU Guix, Bazel, Reproducible Builds Framework, Apko (Chainguard), Sigstore(Cosign,Fulcio, Rekor), Notary, In-Toto, The Update Framework (TUF), OpenSSL, GnuPG, Bouncy Castle, Keylime, Ethereum Attestation Service (EAS), Kyverno, OPA, SPIFFE/SPIRE, Hermeto, OWASP Threat Dragon, OWASP Amass, CAIRIS, Threagile, Open-Needs, rmtoo, OpenRMF® OSS | [Produce Well-Secured Software (PW), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-pw/) |
| SSDF-2-PW.2 | SSDF | Phase 2 (Build and Deploy) | PW.2.1 | Review the Software Design to Verify Compliance with Security Requirements and Risk Information | OPA, Kyverno, Checkov, KICS (Keeping Infrastructure as Code Secure), Semgrep, Trivy (Config Scanning), ThreatSpec, Cartography, kube-score, Dependabot, OpenRMF, ESLint, Grype, Clair, Terrascan, Gerrit | [Produce Well-Secured Software (PW), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-pw/) |
| SSDF-2-PW.4 | SSDF | Phase 2 (Build and Deploy) | PW.4.1, PW.4.2, PW.4.3 (Moved to PW.1.3), PW.4.4 | Reuse Existing, Well-Secured Software When Feasible Instead of Duplicating Functionality | Kyverno, OPA, Checkovn, KICS (Keeping Infrastructure as Code Secure), Trivy, CIS-CAT Lite, DevSec Hardening Framework, kube-score, OpenSCAP, CycloneDX, SPDX, ArtifactHub, JFrog Artifactory OSS, Sonartype Nexus OSS, Harbor, GitLab Signing, GitHub CodeQL, AquaSec Trivy, Allstar, OWASP SAMM, OWASP ASVS, OWASP Defectdojo, OWASP Dependency-Check, Gitea, GitLab (Community Edition), Pytest, Selenium, Playwright, OWASP ZAP, TestNG, Cucumber, Clair, Grype, Bandit for Python, Semgrep, Brakeman, Gitleaks, TruffleHog, OSS Review Toolkit (ORT), FOSSA (Community Edition), ScanCode Toolkit, Tern, Open Policy Agent (OPA), rebuildered | [Produce Well-Secured Software (PW), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-pw/) |
| SSDF-2-PW.5 | SSDF | Phase 2 (Build and Deploy) | PW.5.1 | Create Source Code by Adhering to Secure Coding Practices | Artifactory Community Edition, Nexus Repository OSS, Harbor, Sigstore(Cosign,Fulcio, Rekor), Clair, In-Toto, The Update Framework (TUF), Notary (v2), Tekton Chains, Semgrep, Bandit for Python, FindBugs, SpotBugs, SonarQube, OWASP ZAP, Arachni, OWASP Dependency-Check | [Produce Well-Secured Software (PW), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-pw/) |
| SSDF-2-PW.6 | SSDF | Phase 2 (Build and Deploy) | PW.6.1, PW.6.2 | Configure the Compilation, Interpreter, and Build Processes to Improve Executable Security | Semgrep, SonarQube Community, Bandit, Gosec, Brakeman, FindSecBugs, Trivy, Grype, Syft, OWASP Dependency Track, Gitleaks, Reproducible Builds, Bazel, Meson, Apache Maven, Yocto Project, AOSP Build System, Hermeto, Hoppr | [Produce Well-Secured Software (PW), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-pw/) |
| SSDF-2-PW.7 | SSDF | Phase 2 (Build and Deploy) | PW.7.1, PW.7.2 | Review and/or Analyze Human-Readable Code to Identify Vulnerabilities and Verify Compliance with Security Requirements | Semgrep, SonarQube Community Edition, CodeQL, GitLeaks, GitHub, GitLab, DefectDojo, Sigstore Cosign, OWASP Dependency-Check, OWASP ZAP, Retire.js, Fossa, Bandit for Python, Checkmarx KICS, Cppcheck for C++, FindSecBugs, GitHub CodeQL, PMD, SpotBugs, Danger JS | [Produce Well-Secured Software (PW), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-pw/) |
| SSDF-2-PW.8 | SSDF | Phase 2 (Build and Deploy) | PW.8.1, PW.8.2 | Test Executable Code to Identify Vulnerabilities and Verify Compliance with Security Requirements | Trivy, Grype, Syft, OpenSCAP, CIS-CAT Lite, Zap (Zed Attack Proxy), In-toto, Sigstore Cosign Attestations | [Produce Well-Secured Software (PW), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-pw/) |
| SSDF-2-PW.9 | SSDF | Phase 2 (Build and Deploy) | PW.9.1, PW.9.2 | Configure Software to Have Secure Settings by Default | DevSec Hardening Framework, Chainguard Apko, Trivy, Checkov, KICS, OpenSCAP, Sigstore Cosign, In-Toto, CIS-CAT Lite, Kyverno, OPA Conftest | [Produce Well-Secured Software (PW), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-pw/) |
| SSDF-2-RV.1 | SSDF | Phase 2 (Build and Deploy) | RV.1.1, RV.1.2, RV.1.3 | Identify and Confirm Vulnerabilities on an Ongoing Basis | OSV-Scanner, Ortelius, OSV Vulnerability Database, Grype, Vulners CLI/API, cve-bin-tool, Semgrep, Bandit, SonarQube Community Edition, OWASP ZAP, GitHub Security Policy, Disclose.io templates, OpenSSF Vulnerability Disclosure Guide | [Respond to Vulnerabilities (RV), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-rv/) |
| SSDF-2-RV.2 | SSDF | Phase 2 (Build and Deploy) | RV.2.1, RV.2.2 | Assess, Prioritize, and Remediate Vulnerabilities | GUAC, Renovate, Ortelius, DefectDojo, OWASP Dependency-Track, EPSS (Exploit Prediction Scoring System), Vulners API, CVSS Calculator (FIRST), Sigstore / Cosign, OWASP ModSecurity CRS, Falco | [Respond to Vulnerabilities (RV), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-rv/) |
| SSDF-2-RV.3 | SSDF | Phase 2 (Build and Deploy) | RV.3.1, RV.3.2, RV.3.3, RV.3.4 | Analyze Vulnerabilities to Identify Their Root Causes | Semgreps, CodeQL, SonarQube CE, DefectDojo, Dependency-Track, Grafeas, cwe-checker, Joern, OpenSAMM (OWASP Software Assurance Maturity Model), OpenSSF Scorecards, OSCAL (NIST), Allstar (by OpenSSF) | [Respond to Vulnerabilities (RV), Phase 2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-rv/) |
| SSDF-3-PO.1 | SSDF | Phase 3 (Post Deployment) | PO.1.1, PO.1.2 | Define Security Requirements for Software Development | Open Policy Agent, InspecLog, Ortelius Evidence Store, DefectDojo | [Prepare the Organization (PO), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-po/) |
| SSDF-3-PO.2 | SSDF | Phase 3 (Post Deployment) | PO.2.1, PO.2.2, PO.2.3 | Implement Roles and Responsibilities | Git, Ortelius Evidence Store, Backstage, DefectDojo, Kubernetes RBAC / OPA Gatekeepr, ArgoCD, Falco, Prometheus + Alertmanager | [Prepare the Organization (PO), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-po/) |
| SSDF-3-PO.3 | SSDF | Phase 3 (Post Deployment) | PO.3.1, PO.3.2, PO.3.3 | Implement Supporting Toolchains | OWASP Dependency Track, Ortelius Evidence Store, Syft, Trivy, Clair, Grype, In-Toto, Sigstore cosign, Sigstore Rekor, Open Policy Agent, Inspec, The Hive, Konflux-ci software factory for Tekton, In-toto framework, DefectDojo | [Prepare the Organization (PO), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-po/) |
| SSDF-3-PO.4 | SSDF | Phase 3 (Post Deployment) | PO.4.1, PO.4.2 | Define and Use Criteria for Software Security Checks | Falco, AuditD, OSQuery, Prometheus and Loki, Ortelius Evidence Store, Syft, OpenSCAP, Wazuh SIEM, Grype, In-Toto, Sigstore Rekor, Inspec, Trivy, DefectDojo | [Prepare the Organization (PO), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-po/) |
| SSDF-3-PO.5 | SSDF | Phase 3 (Post Deployment) | PO.5.1, PO.5.2 | Implement and Maintain Secure Environments for Software Development | Inspec, OpenSCAP, OSQuery, Kube-bench, Open Policy Agent - GateKeeper, Kyverno, Jenkins, Nexus Repository OSS, Harbor, Wazuh SIEM, Falco, Prometheus + Alertmanager, In-Toto, Sigstore Rekor | [Prepare the Organization (PO), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-po/) |
| SSDF-3-PS.1 | SSDF | Phase 3 (Post Deployment) | PS.1.1 | Protect All Forms of Code from Unauthorized Access and Tampering | Cosign Sigstore, Rekor Sigstore, In-Toto, Gnu Privacy GuardG, Harbor, Sonatype Nexus OSS, JFrog Artifactory OSS, Tripwire OSS, AIDE (Advanced Intrusion Detection Environment), Falco, Kubernetes RBAC + OPA Gatekeeper, Keycloak, Wazuh, Ortelius Evidence Store, Syft, OWASP Dependency-Track | [Protect the Software (PS), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-ps/) |
| SSDF-3-PS.2 | SSDF | Phase 3 (Post Deployment) | PS.2.1 | Provide a Mechanism for Verifying Software Release Integrity | Harbor, Sonatype Nexus OSS, JFrog Artifactory OSS, GitHub, Sigstore cosign, Sigstore Rekor, Gnu Privacy Guard, In-Toto, Ortelius, Syft, Hoppr, OWASP Dependency-Track, AIDE (Advanced Intrusion Detection Environment), Tripwire OSS, Wazuh, AuditD, Kubernetes RBAC / Keycloak | [Protect the Software (PS), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-ps/) |
| SSDF-3-PS.3 | SSDF | Phase 3 (Post Deployment) | PS.3.1, PS.3.2 | Archive and Protect Each Software Release | Syft, Trivy, In-Toto, Cosign Attest, Gnu Privacy Guard, Rekor, Tripwire OSS, AIDE (Advanced Intrusion Detection Environment), Ortelius Evidence Store, Dependency Track, Harbor, CycloneDX BOM Portal (OSS), Hoppr | [Protect the Software (PS), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-ps/) |
| SSDF-3-PW.1 | SSDF | Phase 3 (Post Deployment) | PW.1.1, PW.1.2, PW.1.3 | Design Software to Meet Security Requirements and Mitigate Security Risks | Semgrep, Wapiti, Zap (Zed Attack Proxy), Inspec, Ortelius, OpenSCAP, Falco, Wazuh, AuditD, Syft, Hoppr, OWASP Dependency-Track, Trivy, Grype | [Produce Well-Secured Software (PW), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-pw/) |
| SSDF-3-PW.2 | SSDF | Phase 3 (Post Deployment) | PW.2.1 | Review the Software Design to Verify Compliance with Security Requirements and Risk Information | Sigstore Cosign, Rekore, In-Toto, Tripwire OSS, Semgrep, GitHub CodeQL, Wapiti, Ortelius, Zap (Zed Attack Proxy), Nikto, OpenSCAP, DefectDojo | [Produce Well-Secured Software (PW), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-pw/) |
| SSDF-3-PW.4 | SSDF | Phase 3 (Post Deployment) | PW.4.1, PW.4.2, PW.4.3 (Moved to PW.1.3), PW.4.4 | Reuse Existing, Well-Secured Software When Feasible Instead of Duplicating Functionality | Git, Rekore, Ortelius, Trivy, Grype, Clair, OpenVAS / Greenbone, Syft, OWASP Dependency-Track, Vulnix, Kyverno, Falco, Nikto, Keel, Kured, DefectDojo, The Hive | [Produce Well-Secured Software (PW), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-pw/) |
| SSDF-3-PW.5 | SSDF | Phase 3 (Post Deployment) | PW.5.1 | Create Source Code by Adhering to Secure Coding Practices | Trivy, Grype, Clair, Syft, Inspec, OpenSCAP, Kube-bench, Kube-hunter, Falco, AIDE, osquery, Open Policy Agent, Kyverno, DefectDojo, Rekor | [Produce Well-Secured Software (PW), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-pw/) |
| SSDF-3-PW.6 | SSDF | Phase 3 (Post Deployment) | PW.6.1, PW.6.2 | Configure the Compilation, Interpreter, and Build Processes to Improve Executable Security | Trivy, Syft, DefectDojo, Keel, Kured, Argo Rollouts, OpenVAS, Rekor | [Produce Well-Secured Software (PW), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-pw/) |
| SSDF-3-PW.7 | SSDF | Phase 3 (Post Deployment) | PW.7.1, PW.7.2 | Review and/or Analyze Human-Readable Code to Identify Vulnerabilities and Verify Compliance with Security Requirements | Semgrep, GitHub CodeQL, DefectDojo, Rekor | [Produce Well-Secured Software (PW), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-pw/) |
| SSDF-3-PW.8 | SSDF | Phase 3 (Post Deployment) | PW.8.1, PW.8.2 | Test Executable Code to Identify Vulnerabilities and Verify Compliance with Security Requirements | Trivy, Grype, Ortelius, OpenVAS / Greenbone, Inspec, OpenSCAP, Wapiti, Zap (Zed Attack Proxy) | [Produce Well-Secured Software (PW), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-pw/) |
| SSDF-3-PW.9 | SSDF | Phase 3 (Post Deployment) | PW.9.1, PW.9.2 | Configure Software to Have Secure Settings by Default | Ortelius, Inspec, OpenSCAP, Falco, Wazuh, Ansible, Saltstack, Git | [Produce Well-Secured Software (PW), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-pw/) |
| SSDF-3-RV.1 | SSDF | Phase 3 (Post Deployment) | RV.1.1, RV.1.2, RV.1.3 | Identify and Confirm Vulnerabilities on an Ongoing Basis | OWASP Dependency Track, Ortelius, DefectDojo, Trivy, Grype, OpenSCAP, VEX (Vulnerability Exploitability eXchange) + OpenVEX, Syft, Hoppr | [Respond to Vulnerabilities (RV), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-rv/) |
| SSDF-3-RV.2 | SSDF | Phase 3 (Post Deployment) | RV.2.1, RV.2.2 | Assess, Prioritize, and Remediate Vulnerabilities | DefectDojo, OWASP Dependency Track, Ortelius, Jenkins, OPA (Open Policy Agent), Trivy, Grype, GitHub/GitLab Issues + Automation Bots, Kubebench, Falco (Runtime Security) | [Respond to Vulnerabilities (RV), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-rv/) |
| SSDF-3-RV.3 | SSDF | Phase 3 (Post Deployment) | RV.3.1, RV.3.2, RV.3.3, RV.3.4 | Analyze Vulnerabilities to Identify Their Root Causes | Ortelius, DefectDojo, GitHub, Syft, Dependency Track, Semgrep, OpenSCAP, Trivy, Grype, OSQuery | [Respond to Vulnerabilities (RV), Phase 3](https://cybersecurity.cd.foundation/docs/ssdf/phase-3/ssdf-rv/) |
<!-- END GENERATED: ssdf -->

## EU Cyber Resilience Act

<!-- BEGIN GENERATED: cra -->
| ID | Standard | Phase | Reference | Requirement | Mapped tools | Source |
| --- | --- | --- | --- | --- | --- | --- |
| CRA-1-01 | CRA | Phase 1 (Code and Prebuild) | Article 13(2)–(3) | Cybersecurity risk assessment | OWASP Threat Dragon | [Security Risk Assessment, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/cra-security-risk-assessment/#cra-requirements-and-open-source-tooling) |
| CRA-1-02 | CRA | Phase 1 (Code and Prebuild) | Article 13(3) | Threat identification and analysis | OWASP Threat Dragon, OWASP pytm | [Security Risk Assessment, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/cra-security-risk-assessment/#cra-requirements-and-open-source-tooling) |
| CRA-1-03 | CRA | Phase 1 (Code and Prebuild) | Article 13(4), Article 31, Annex VII | Risk assessment documentation | OWASP Threat Dragon, DefectDojo | [Security Risk Assessment, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/cra-security-risk-assessment/#cra-requirements-and-open-source-tooling) |
| CRA-1-04 | CRA | Phase 1 (Code and Prebuild) | Annex I, Part I(1) | Risk-based security controls | Open Policy Agent, Semgrep | [Security Risk Assessment, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/cra-security-risk-assessment/#cra-requirements-and-open-source-tooling) |
| CRA-1-05 | CRA | Phase 1 (Code and Prebuild) | Annex I, Part I(1) | Secure-by-design development | Semgrep, OWASP Threat Dragon | [Secure-by-Design Requirements, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/secure-by-design-requirements/#cra-requirements-and-open-source-tooling) |
| CRA-1-06 | CRA | Phase 1 (Code and Prebuild) | Annex I, Part I(2)(b) | Secure default configurations | Open Policy Agent, Checkov | [Secure-by-Design Requirements, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/secure-by-design-requirements/#cra-requirements-and-open-source-tooling) |
| CRA-1-07 | CRA | Phase 1 (Code and Prebuild) | Annex I, Part I(2)(d)–(f) | Access control and data protection | Semgrep, Gitleaks | [Secure-by-Design Requirements, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/secure-by-design-requirements/#cra-requirements-and-open-source-tooling) |
| CRA-1-08 | CRA | Phase 1 (Code and Prebuild) | Annex I, Part I(2)(g) | Data minimization | Semgrep, Open Policy Agent | [Secure-by-Design Requirements, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/secure-by-design-requirements/#cra-requirements-and-open-source-tooling) |
| CRA-1-09 | CRA | Phase 1 (Code and Prebuild) | Annex I, Part I(2)(j)–(k) | Attack surface reduction and exploit mitigation | OWASP Threat Dragon, Semgrep | [Secure-by-Design Requirements, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/secure-by-design-requirements/#cra-requirements-and-open-source-tooling) |
| CRA-1-10 | CRA | Phase 1 (Code and Prebuild) | Annex I, Part I(2)(c) | Security update readiness | Open Policy Agent, Renovate | [Secure-by-Design Requirements, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/secure-by-design-requirements/#cra-requirements-and-open-source-tooling) |
| CRA-1-11 | CRA | Phase 1 (Code and Prebuild) | Article 13(5) | Third-party dependency due diligence | OpenSSF Scorecard, OSV-Scanner | [Third-Party Dependency Due Diligence, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/third-party-dependency-due-diligence/#cra-requirements-and-open-source-tooling) |
| CRA-1-12 | CRA | Phase 1 (Code and Prebuild) | Article 13(5) | Open-source project security assessment | OpenSSF Scorecard | [Third-Party Dependency Due Diligence, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/third-party-dependency-due-diligence/#cra-requirements-and-open-source-tooling) |
| CRA-1-13 | CRA | Phase 1 (Code and Prebuild) | Annex I, Part II(1) | Dependency identification and inventory | Syft, CycloneDX | [Third-Party Dependency Due Diligence, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/third-party-dependency-due-diligence/#cra-requirements-and-open-source-tooling) |
| CRA-1-14 | CRA | Phase 1 (Code and Prebuild) | Annex I, Part II(1)–(2) | Known vulnerability identification | OSV-Scanner, OWASP Dependency-Check | [Third-Party Dependency Due Diligence, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/third-party-dependency-due-diligence/#cra-requirements-and-open-source-tooling) |
| CRA-1-15 | CRA | Phase 1 (Code and Prebuild) | Article 13(5)–(6) | Dependency vulnerability response | Renovate, OSV-Scanner | [Third-Party Dependency Due Diligence, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/third-party-dependency-due-diligence/#cra-requirements-and-open-source-tooling) |
| CRA-1-16 | CRA | Phase 1 (Code and Prebuild) | Annex I, Part II(5) | Coordinated vulnerability disclosure policy | GitHub Security Advisories, DefectDojo | [Vulnerability Disclousres Preperation, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/vulnerability-disclosure-preparation/#cra-requirements-and-open-source-tooling) |
| CRA-1-17 | CRA | Phase 1 (Code and Prebuild) | Annex I, Part II(6) | Vulnerability reporting contact | GitHub Private Vulnerability Reporting | [Vulnerability Disclousres Preperation, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/vulnerability-disclosure-preparation/#cra-requirements-and-open-source-tooling) |
| CRA-1-18 | CRA | Phase 1 (Code and Prebuild) | Annex I, Part II(2), Article 13(6) | Vulnerability triage and remediation planning | DefectDojo, OSV | [Vulnerability Disclousres Preperation, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/vulnerability-disclosure-preparation/#cra-requirements-and-open-source-tooling) |
| CRA-1-19 | CRA | Phase 1 (Code and Prebuild) | Annex I, Part II(4) | Security advisory preparation | GitHub Security Advisories, OSV | [Vulnerability Disclousres Preperation, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/vulnerability-disclosure-preparation/#cra-requirements-and-open-source-tooling) |
| CRA-1-20 | CRA | Phase 1 (Code and Prebuild) | Article 14 | Regulatory reporting readiness | DefectDojo, TheHive | [Vulnerability Disclousres Preperation, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/vulnerability-disclosure-preparation/#cra-requirements-and-open-source-tooling) |
| CRA-2-01 | CRA | Phase 2 (Build and Deploy) | Annex I, Part I(2)(f) | Software integrity protection | Sigstore Cosign, Harbor | [Artifact Integrity and Secure Distribution, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/artifact-integrity-and-secure-distribution/#cra-requirements-and-open-source-tooling) |
| CRA-2-02 | CRA | Phase 2 (Build and Deploy) | Annex I, Part I(2)(c) | Secure update capability | TUF, Sigstore Cosign | [Artifact Integrity and Secure Distribution, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/artifact-integrity-and-secure-distribution/#cra-requirements-and-open-source-tooling) |
| CRA-2-03 | CRA | Phase 2 (Build and Deploy) | Annex I, Part II(7) | Secure update distribution | TUF, Sigstore Cosign, Harbor | [Artifact Integrity and Secure Distribution, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/artifact-integrity-and-secure-distribution/#cra-requirements-and-open-source-tooling) |
| CRA-2-04 | CRA | Phase 2 (Build and Deploy) | Annex I, Part II(8) | Security update delivery and user information | Harbor, Flux, Argo CD | [Artifact Integrity and Secure Distribution, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/artifact-integrity-and-secure-distribution/#cra-requirements-and-open-source-tooling) |
| CRA-2-05 | CRA | Phase 2 (Build and Deploy) | Article 13(4), Annex VII(2)(c) | Build and release traceability | in-toto, SLSA, Tekton Chains | [Artifact Integrity and Secure Distribution, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/artifact-integrity-and-secure-distribution/#cra-requirements-and-open-source-tooling) |
| CRA-2-06 | CRA | Phase 2 (Build and Deploy) | Annex I, Part I(2)(f) | Deployment integrity verification | Kyverno, OPA Gatekeeper, Sigstore Cosign | [Artifact Integrity and Secure Distribution, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/artifact-integrity-and-secure-distribution/#cra-requirements-and-open-source-tooling) |
| CRA-2-07 | CRA | Phase 2 (Build and Deploy) | Annex I, Part I(2)(a) | Known exploitable vulnerability checks | Trivy, Grype, OSV-Scanner | [Release Security Validation, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/cra-release-security-validation/#cra-requirements-and-open-source-tooling) |
| CRA-2-08 | CRA | Phase 2 (Build and Deploy) | Annex I, Part II(3) | Security testing and validation | OWASP ZAP, Trivy, Semgrep | [Release Security Validation, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/cra-release-security-validation/#cra-requirements-and-open-source-tooling) |
| CRA-2-09 | CRA | Phase 2 (Build and Deploy) | Annex I, Part I(2)(b), (d)–(g) | Secure configuration and data protection | Kyverno, Open Policy Agent, OWASP ZAP | [Release Security Validation, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/cra-release-security-validation/#cra-requirements-and-open-source-tooling) |
| CRA-2-10 | CRA | Phase 2 (Build and Deploy) | Annex I, Part I(2)(h)–(l) | Product security and resilience | OWASP ZAP, Trivy, Checkov | [Release Security Validation, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/cra-release-security-validation/#cra-requirements-and-open-source-tooling) |
| CRA-2-11 | CRA | Phase 2 (Build and Deploy) | Article 13(2)–(4) | Risk-based release approval | DefectDojo, Open Policy Agent | [Release Security Validation, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/cra-release-security-validation/#cra-requirements-and-open-source-tooling) |
| CRA-2-12 | CRA | Phase 2 (Build and Deploy) | Annex I, Part II(1) | SBOM generation | Syft, CycloneDX, SPDX | [SBOM Genearation and Management, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/sbom-generation-and-management/#cra-requirements-and-open-source-tooling) |
| CRA-2-13 | CRA | Phase 2 (Build and Deploy) | Annex I, Part II(1) | Software component identification | Syft, OWASP Dependency-Track | [SBOM Genearation and Management, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/sbom-generation-and-management/#cra-requirements-and-open-source-tooling) |
| CRA-2-14 | CRA | Phase 2 (Build and Deploy) | Annex I, Part II(1)–(2) | SBOM-based vulnerability analysis | OWASP Dependency-Track, OSV-Scanner, Grype | [SBOM Genearation and Management, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/sbom-generation-and-management/#cra-requirements-and-open-source-tooling) |
| CRA-2-15 | CRA | Phase 2 (Build and Deploy) | Article 13(5), Annex I, Part II(1) | Third-party dependency traceability | CycloneDX, Syft | [SBOM Genearation and Management, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/sbom-generation-and-management/#cra-requirements-and-open-source-tooling) |
| CRA-2-16 | CRA | Phase 2 (Build and Deploy) | Article 31, Annex VII(2)(b), (8) | SBOM retention and documentation | OWASP Dependency-Track, CycloneDX, SPDX | [SBOM Genearation and Management, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/sbom-generation-and-management/#cra-requirements-and-open-source-tooling) |
| CRA-2-17 | CRA | Phase 2 (Build and Deploy) | Article 13(12), Article 31 | Technical documentation preparation | CycloneDX, Syft, Tekton Chains | [Technical Documenatation and Evidence, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/technical-documentation-and-evidence/#cra-requirements-and-open-source-tooling) |
| CRA-2-18 | CRA | Phase 2 (Build and Deploy) | Annex VII(1)–(2) | Product and release documentation | CycloneDX, SPDX | [Technical Documenatation and Evidence, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/technical-documentation-and-evidence/#cra-requirements-and-open-source-tooling) |
| CRA-2-19 | CRA | Phase 2 (Build and Deploy) | Annex VII(3)–(4) | Cybersecurity risk and support-period documentation | DefectDojo, Open Policy Agent | [Technical Documenatation and Evidence, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/technical-documentation-and-evidence/#cra-requirements-and-open-source-tooling) |
| CRA-2-20 | CRA | Phase 2 (Build and Deploy) | Annex VII(6) | Security test evidence | OWASP ZAP, Trivy, Tekton Chains | [Technical Documenatation and Evidence, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/technical-documentation-and-evidence/#cra-requirements-and-open-source-tooling) |
| CRA-2-21 | CRA | Phase 2 (Build and Deploy) | Annex VII(2)(b), (8) | SBOM and vulnerability handling evidence | OWASP Dependency-Track, CycloneDX | [Technical Documenatation and Evidence, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/technical-documentation-and-evidence/#cra-requirements-and-open-source-tooling) |
| CRA-2-22 | CRA | Phase 2 (Build and Deploy) | Article 13(12)–(13), Article 31 | Documentation maintenance and retention | Harbor, in-toto | [Technical Documenatation and Evidence, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/technical-documentation-and-evidence/#cra-requirements-and-open-source-tooling) |
| CRA-2-23 | CRA | Phase 2 (Build and Deploy) | Articles 28–30, Article 32 | Conformity assessment evidence | SLSA, Tekton Chains, Sigstore Cosign | [Technical Documenatation and Evidence, Phase 2](https://cybersecurity.cd.foundation/docs/cra/phase-2/technical-documentation-and-evidence/#cra-requirements-and-open-source-tooling) |
| CRA-3-01 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(1) | Affected-component identification | OWASP Dependency-Track, OSV.dev, Ortelius | [Affected-Product Identification, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/affected-product-identification/#cra-requirements-and-open-source-tooling) |
| CRA-3-02 | CRA | Phase 3 (Post Deployment) | Article 13(8), Annex I, Part II(2) | Product vulnerability impact assessment | Ortelius, DefectDojo, OWASP Dependency-Track | [Affected-Product Identification, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/affected-product-identification/#cra-requirements-and-open-source-tooling) |
| CRA-3-03 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(1)–(2) | Release and deployment traceability | Ortelius, Argo CD, Flux | [Affected-Product Identification, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/affected-product-identification/#cra-requirements-and-open-source-tooling) |
| CRA-3-04 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(2) | Vulnerability blast-radius assessment | Ortelius, OWASP Dependency-Track | [Affected-Product Identification, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/affected-product-identification/#cra-requirements-and-open-source-tooling) |
| CRA-3-05 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(2), (4) | Remediation ownership and affected-product communication | Ortelius, DefectDojo | [Affected-Product Identification, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/affected-product-identification/#cra-requirements-and-open-source-tooling) |
| CRA-3-06 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(1)–(2) | Vulnerability status and exploitability documentation | OpenVEX, CycloneDX, Ortelius | [Affected-Product Identification, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/affected-product-identification/#cra-requirements-and-open-source-tooling) |
| CRA-3-07 | CRA | Phase 3 (Post Deployment) | Article 13(8) | Ongoing vulnerability management | OWASP Dependency-Track, Ortelius | [Continuous Vulernability Management, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/cra-continuous-vulnerability-management/#cra-requirements-and-open-source-tooling) |
| CRA-3-08 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(1) | Continuous component vulnerability identification | OWASP Dependency-Track, OSV.dev, Grype | [Continuous Vulernability Management, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/cra-continuous-vulnerability-management/#cra-requirements-and-open-source-tooling) |
| CRA-3-09 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(2) | Vulnerability risk assessment and prioritization | DefectDojo, Ortelius, OSV-Scanner | [Continuous Vulernability Management, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/cra-continuous-vulnerability-management/#cra-requirements-and-open-source-tooling) |
| CRA-3-10 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(3) | Continuous security testing | Trivy, OWASP ZAP, Wazuh | [Continuous Vulernability Management, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/cra-continuous-vulnerability-management/#cra-requirements-and-open-source-tooling) |
| CRA-3-11 | CRA | Phase 3 (Post Deployment) | Article 13(5), Annex I, Part II(1)–(2) | Third-party component vulnerability monitoring | OSV-Scanner, OWASP Dependency-Track, OpenSSF Scorecard | [Continuous Vulernability Management, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/cra-continuous-vulnerability-management/#cra-requirements-and-open-source-tooling) |
| CRA-3-12 | CRA | Phase 3 (Post Deployment) | Article 13(8), Annex I, Part II(2) | Vulnerability lifecycle tracking | DefectDojo, Ortelius | [Continuous Vulernability Management, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/cra-continuous-vulnerability-management/#cra-requirements-and-open-source-tooling) |
| CRA-3-13 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(2) | Vulnerability remediation | Renovate, DefectDojo, Ortelius | [Remediation and Security Update, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/remediation-and-security-updates/#cra-requirements-and-open-source-tooling) |
| CRA-3-14 | CRA | Phase 3 (Post Deployment) | Article 13(6) | Third-party vulnerability remediation coordination | GitHub Security Advisories, Renovate | [Remediation and Security Update, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/remediation-and-security-updates/#cra-requirements-and-open-source-tooling) |
| CRA-3-15 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(2) | Dependency and application updates | Renovate, Trivy, Grype | [Remediation and Security Update, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/remediation-and-security-updates/#cra-requirements-and-open-source-tooling) |
| CRA-3-16 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(2) | Separation of security and functionality updates | Renovate, Argo CD, Flux | [Remediation and Security Update, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/remediation-and-security-updates/#cra-requirements-and-open-source-tooling) |
| CRA-3-17 | CRA | Phase 3 (Post Deployment) | Annex I, Part I(2)(c) | Security update capability | The Update Framework (TUF), Sigstore Cosign | [Remediation and Security Update, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/remediation-and-security-updates/#cra-requirements-and-open-source-tooling) |
| CRA-3-18 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(7) | Secure update distribution | The Update Framework (TUF), Sigstore Cosign, Harbor | [Remediation and Security Update, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/remediation-and-security-updates/#cra-requirements-and-open-source-tooling) |
| CRA-3-19 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(8) | Timely update availability and user advisories | Argo CD, Flux, GitHub Security Advisories | [Remediation and Security Update, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/remediation-and-security-updates/#cra-requirements-and-open-source-tooling) |
| CRA-3-20 | CRA | Phase 3 (Post Deployment) | Article 13(8)–(9) | Support-period security maintenance | Harbor, Ortelius | [Remediation and Security Update, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/remediation-and-security-updates/#cra-requirements-and-open-source-tooling) |
| CRA-3-21 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(2)–(3) | Remediation validation | Trivy, Grype, OWASP Dependency-Track | [Remediation and Security Update, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/remediation-and-security-updates/#cra-requirements-and-open-source-tooling) |
| CRA-3-22 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(5) | Coordinated vulnerability disclosure | GitHub Security Advisories, DefectDojo | [Vulnerability Disclosure and Regulatory Reporting, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/vulnerability-disclosure-and-regulatory-reporting/#cra-requirements-and-open-source-tooling) |
| CRA-3-23 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(6) | Vulnerability reporting channels | GitHub Private Vulnerability Reporting, security.txt | [Vulnerability Disclosure and Regulatory Reporting, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/vulnerability-disclosure-and-regulatory-reporting/#cra-requirements-and-open-source-tooling) |
| CRA-3-24 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(4) | Public disclosure of fixed vulnerabilities | GitHub Security Advisories, OSV, CSAF | [Vulnerability Disclosure and Regulatory Reporting, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/vulnerability-disclosure-and-regulatory-reporting/#cra-requirements-and-open-source-tooling) |
| CRA-3-25 | CRA | Phase 3 (Post Deployment) | Article 14(1)–(2) | Actively exploited vulnerability reporting | TheHive, DefectDojo, Ortelius | [Vulnerability Disclosure and Regulatory Reporting, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/vulnerability-disclosure-and-regulatory-reporting/#cra-requirements-and-open-source-tooling) |
| CRA-3-26 | CRA | Phase 3 (Post Deployment) | Article 14(3)–(5) | Severe security incident reporting | Wazuh, Falco, TheHive | [Vulnerability Disclosure and Regulatory Reporting, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/vulnerability-disclosure-and-regulatory-reporting/#cra-requirements-and-open-source-tooling) |
| CRA-3-27 | CRA | Phase 3 (Post Deployment) | Article 14(2), (4) | Regulatory notification timelines | TheHive, DefectDojo | [Vulnerability Disclosure and Regulatory Reporting, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/vulnerability-disclosure-and-regulatory-reporting/#cra-requirements-and-open-source-tooling) |
| CRA-3-28 | CRA | Phase 3 (Post Deployment) | Articles 14 and 16 | Regulatory notification submission | TheHive, DefectDojo | [Vulnerability Disclosure and Regulatory Reporting, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/vulnerability-disclosure-and-regulatory-reporting/#cra-requirements-and-open-source-tooling) |
| CRA-3-29 | CRA | Phase 3 (Post Deployment) | Annex I, Part II(4), (8) | User security advisories | GitHub Security Advisories, CSAF | [Vulnerability Disclosure and Regulatory Reporting, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/vulnerability-disclosure-and-regulatory-reporting/#cra-requirements-and-open-source-tooling) |
| CRA-3-30 | CRA | Phase 3 (Post Deployment) | Article 13(6) | Upstream vulnerability coordination | GitHub Security Advisories, OSV | [Vulnerability Disclosure and Regulatory Reporting, Phase 3](https://cybersecurity.cd.foundation/docs/cra/phase-3/vulnerability-disclosure-and-regulatory-reporting/#cra-requirements-and-open-source-tooling) |

Listed in this section without a mapping table: [Compliance Evidence Summary, Phase 1](https://cybersecurity.cd.foundation/docs/cra/phase-1/compliance-evidence-summary/).
<!-- END GENERATED: cra -->

## AI security

<!-- BEGIN GENERATED: ai -->
| ID | Standard | Phase | Reference | Requirement | Mapped tools | Source |
| --- | --- | --- | --- | --- | --- | --- |
| AI-1-01 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PO.2, PO.5 | Agent identity management | Keycloak, SPIRE | [AI Agent Identity and Permissions, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-agent-identity-and-permissions/#ai-security-requirements-and-open-source-tooling) |
| AI-1-02 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PO.5; OWASP LLM06 | Least-privilege access | Open Policy Agent, Casbin | [AI Agent Identity and Permissions, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-agent-identity-and-permissions/#ai-security-requirements-and-open-source-tooling) |
| AI-1-03 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PO.5, PS.1 | Credential and secrets protection | SOPS, External Secrets Operator | [AI Agent Identity and Permissions, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-agent-identity-and-permissions/#ai-security-requirements-and-open-source-tooling) |
| AI-1-04 | AI | Phase 1 (Code and Prebuild) | OWASP LLM06 | Tool authorization | Open Policy Agent, Conftest | [AI Agent Identity and Permissions, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-agent-identity-and-permissions/#ai-security-requirements-and-open-source-tooling) |
| AI-1-05 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PO.5; OWASP LLM06 | Agent execution isolation | Podman, gVisor | [AI Agent Identity and Permissions, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-agent-identity-and-permissions/#ai-security-requirements-and-open-source-tooling) |
| AI-1-06 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PS.1, PS.2 | Change authorization | Gitea, Open Policy Agent | [AI Agent Identity and Permissions, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-agent-identity-and-permissions/#ai-security-requirements-and-open-source-tooling) |
| AI-1-07 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PO.3; OWASP LLM06 | Agent activity auditing | OpenTelemetry, Falco | [AI Agent Identity and Permissions, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-agent-identity-and-permissions/#ai-security-requirements-and-open-source-tooling) |
| AI-1-08 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PW.1, PW.2 | AI application threat modeling | OWASP Threat Dragon, OWASP pytm | [AI Application Threat Modeling, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-application-threat-modeling/#ai-security-requirements-and-open-source-tooling) |
| AI-1-09 | AI | Phase 1 (Code and Prebuild) | OWASP LLM01 | Prompt injection risk assessment | OWASP Threat Dragon, Promptfoo | [AI Application Threat Modeling, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-application-threat-modeling/#ai-security-requirements-and-open-source-tooling) |
| AI-1-10 | AI | Phase 1 (Code and Prebuild) | OWASP LLM06 | Excessive agency assessment | OWASP Threat Dragon, Open Policy Agent | [AI Application Threat Modeling, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-application-threat-modeling/#ai-security-requirements-and-open-source-tooling) |
| AI-1-11 | AI | Phase 1 (Code and Prebuild) | OWASP LLM02 | Sensitive information exposure | Microsoft Presidio, OWASP Threat Dragon | [AI Application Threat Modeling, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-application-threat-modeling/#ai-security-requirements-and-open-source-tooling) |
| AI-1-12 | AI | Phase 1 (Code and Prebuild) | OWASP LLM05 | Unsafe output handling | OWASP pytm, Semgrep | [AI Application Threat Modeling, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-application-threat-modeling/#ai-security-requirements-and-open-source-tooling) |
| AI-1-13 | AI | Phase 1 (Code and Prebuild) | OWASP LLM08 | Retrieval and vector security | OWASP Threat Dragon, Garak | [AI Application Threat Modeling, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-application-threat-modeling/#ai-security-requirements-and-open-source-tooling) |
| AI-1-14 | AI | Phase 1 (Code and Prebuild) | NIST AI RMF MAP, MEASURE | AI risk assessment | OWASP Threat Dragon, DefectDojo | [AI Application Threat Modeling, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-application-threat-modeling/#ai-security-requirements-and-open-source-tooling) |
| AI-1-15 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PW.1, PW.2 | Security requirements definition | OWASP pytm, Open Policy Agent | [AI Application Threat Modeling, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-application-threat-modeling/#ai-security-requirements-and-open-source-tooling) |
| AI-1-16 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PW.4; OWASP LLM03 | Third-party AI dependency review | OSV-Scanner, Trivy | [AI Model and Data Supply Chain, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-model-and-data-supply-chain/#ai-security-requirements-and-open-source-tooling) |
| AI-1-17 | AI | Phase 1 (Code and Prebuild) | NIST SP 800-218A; OWASP LLM03 | AI model provenance | Git LFS, DVC | [AI Model and Data Supply Chain, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-model-and-data-supply-chain/#ai-security-requirements-and-open-source-tooling) |
| AI-1-18 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PS.2, PS.3 | Model integrity verification | Sigstore Cosign, OpenSSF Model Signing | [AI Model and Data Supply Chain, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-model-and-data-supply-chain/#ai-security-requirements-and-open-source-tooling) |
| AI-1-19 | AI | Phase 1 (Code and Prebuild) | NIST SP 800-218A; OWASP LLM04 | Dataset integrity and poisoning risk | DVC, Great Expectations | [AI Model and Data Supply Chain, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-model-and-data-supply-chain/#ai-security-requirements-and-open-source-tooling) |
| AI-1-20 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PW.4; OWASP LLM03 | AI model file security | ModelScan | [AI Model and Data Supply Chain, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-model-and-data-supply-chain/#ai-security-requirements-and-open-source-tooling) |
| AI-1-21 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PW.4 | Software dependency vulnerability analysis | OSV-Scanner, Trivy | [AI Model and Data Supply Chain, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-model-and-data-supply-chain/#ai-security-requirements-and-open-source-tooling) |
| AI-1-22 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PW.4 | License and usage review | ScanCode Toolkit, ORT | [AI Model and Data Supply Chain, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-model-and-data-supply-chain/#ai-security-requirements-and-open-source-tooling) |
| AI-1-23 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PS.3 | AI component inventory | Syft, CycloneDX, DVC | [AI Model and Data Supply Chain, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-model-and-data-supply-chain/#ai-security-requirements-and-open-source-tooling) |
| AI-1-24 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PS.3; NIST SP 800-218A | AI artifact traceability | DVC, in-toto | [AI Model and Data Supply Chain, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-model-and-data-supply-chain/#ai-security-requirements-and-open-source-tooling) |
| AI-1-25 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PW.5 | Secure coding practices | Semgrep, Bandit | [AI-Assisted Code Development, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-assisted-code-development/#ai-security-requirements-and-open-source-tooling) |
| AI-1-26 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PW.7 | Code review and analysis | Semgrep, SonarQube Community Build | [AI-Assisted Code Development, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-assisted-code-development/#ai-security-requirements-and-open-source-tooling) |
| AI-1-27 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PW.8 | Security testing | OWASP ZAP, pytest | [AI-Assisted Code Development, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-assisted-code-development/#ai-security-requirements-and-open-source-tooling) |
| AI-1-28 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PW.4, PW.7 | Third-party dependency review | OSV-Scanner, Trivy | [AI-Assisted Code Development, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-assisted-code-development/#ai-security-requirements-and-open-source-tooling) |
| AI-1-29 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PW.5, PW.7 | Secrets detection | Gitleaks, detect-secrets | [AI-Assisted Code Development, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-assisted-code-development/#ai-security-requirements-and-open-source-tooling) |
| AI-1-30 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PO.1, PO.4 | Development security policies | Open Policy Agent, Conftest | [AI-Assisted Code Development, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-assisted-code-development/#ai-security-requirements-and-open-source-tooling) |
| AI-1-31 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PS.3 | Software component inventory | Syft, CycloneDX | [AI-Assisted Code Development, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-assisted-code-development/#ai-security-requirements-and-open-source-tooling) |
| AI-1-32 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PW.4 | Licensing and dependency due diligence | ScanCode Toolkit, ORT | [AI-Assisted Code Development, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-assisted-code-development/#ai-security-requirements-and-open-source-tooling) |
| AI-1-33 | AI | Phase 1 (Code and Prebuild) | NIST SP 800-218A; NIST SSDF PO.3, PW.7 | AI development accountability | Open Policy Agent, Semgrep | [AI-Assisted Code Development, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/ai-assisted-code-development/#ai-security-requirements-and-open-source-tooling) |
| AI-1-34 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PS.1 | Prompt and configuration version control | Git, Gitea | [Prompt and Agent Configuration Security, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/prompt-and-agent-configuration-security/#ai-security-requirements-and-open-source-tooling) |
| AI-1-35 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PS.1, PS.2 | Configuration integrity | Git, Sigstore Cosign | [Prompt and Agent Configuration Security, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/prompt-and-agent-configuration-security/#ai-security-requirements-and-open-source-tooling) |
| AI-1-36 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PW.7 | Security review of prompt changes | Gitea, Open Policy Agent | [Prompt and Agent Configuration Security, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/prompt-and-agent-configuration-security/#ai-security-requirements-and-open-source-tooling) |
| AI-1-37 | AI | Phase 1 (Code and Prebuild) | OWASP LLM01 | Prompt injection risk reduction | Promptfoo, Garak | [Prompt and Agent Configuration Security, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/prompt-and-agent-configuration-security/#ai-security-requirements-and-open-source-tooling) |
| AI-1-38 | AI | Phase 1 (Code and Prebuild) | OWASP LLM07 | System prompt information protection | Gitleaks, detect-secrets | [Prompt and Agent Configuration Security, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/prompt-and-agent-configuration-security/#ai-security-requirements-and-open-source-tooling) |
| AI-1-39 | AI | Phase 1 (Code and Prebuild) | OWASP LLM06 | Agent tool configuration security | Open Policy Agent, Conftest | [Prompt and Agent Configuration Security, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/prompt-and-agent-configuration-security/#ai-security-requirements-and-open-source-tooling) |
| AI-1-40 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PO.5; OWASP LLM06 | Configuration access control | Keycloak, Casbin | [Prompt and Agent Configuration Security, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/prompt-and-agent-configuration-security/#ai-security-requirements-and-open-source-tooling) |
| AI-1-41 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PS.1; OWASP LLM01 | Configuration validation | JSON Schema, Conftest | [Prompt and Agent Configuration Security, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/prompt-and-agent-configuration-security/#ai-security-requirements-and-open-source-tooling) |
| AI-1-42 | AI | Phase 1 (Code and Prebuild) | NIST SSDF PO.3, PS.1 | Configuration change traceability | Git, Gitea | [Prompt and Agent Configuration Security, Phase 1](https://cybersecurity.cd.foundation/docs/ai/phase-1/prompt-and-agent-configuration-security/#ai-security-requirements-and-open-source-tooling) |
| AI-2-01 | AI | Phase 2 (Build and Deploy) | NIST SSDF PS.2; OWASP LLM03 | Model provenance verification | OpenSSF Model Signing, in-toto | [AI Model and Artifact Integrity, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-model-and-artifact-integrity/#ai-security-requirements-and-open-source-tooling) |
| AI-2-02 | AI | Phase 2 (Build and Deploy) | NIST SSDF PS.2 | Cryptographic model integrity | OpenSSF Model Signing, Sigstore Cosign | [AI Model and Artifact Integrity, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-model-and-artifact-integrity/#ai-security-requirements-and-open-source-tooling) |
| AI-2-03 | AI | Phase 2 (Build and Deploy) | NIST SSDF PW.4; OWASP LLM03 | Model file security | ModelScan | [AI Model and Artifact Integrity, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-model-and-artifact-integrity/#ai-security-requirements-and-open-source-tooling) |
| AI-2-04 | AI | Phase 2 (Build and Deploy) | NIST SSDF PW.4, PW.7 | Model dependency vulnerability analysis | Trivy, OSV-Scanner | [AI Model and Artifact Integrity, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-model-and-artifact-integrity/#ai-security-requirements-and-open-source-tooling) |
| AI-2-05 | AI | Phase 2 (Build and Deploy) | NIST SSDF PS.3 | Model and dependency inventory | Syft, CycloneDX | [AI Model and Artifact Integrity, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-model-and-artifact-integrity/#ai-security-requirements-and-open-source-tooling) |
| AI-2-06 | AI | Phase 2 (Build and Deploy) | NIST SSDF PS.2, PS.3 | Model version traceability | DVC, Git LFS | [AI Model and Artifact Integrity, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-model-and-artifact-integrity/#ai-security-requirements-and-open-source-tooling) |
| AI-2-07 | AI | Phase 2 (Build and Deploy) | NIST SSDF PS.2 | Build provenance and attestations | SLSA, in-toto | [AI Model and Artifact Integrity, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-model-and-artifact-integrity/#ai-security-requirements-and-open-source-tooling) |
| AI-2-08 | AI | Phase 2 (Build and Deploy) | NIST SSDF PO.1, PS.2 | Artifact admission policies | Kyverno, Open Policy Agent | [AI Model and Artifact Integrity, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-model-and-artifact-integrity/#ai-security-requirements-and-open-source-tooling) |
| AI-2-09 | AI | Phase 2 (Build and Deploy) | NIST SSDF PS.3 | Software component inventory | Syft, CycloneDX | [AI Release Evidence and Inventory, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-release-evidence-and-inventory/#ai-security-requirements-and-open-source-tooling) |
| AI-2-10 | AI | Phase 2 (Build and Deploy) | NIST SP 800-218A; NIST SSDF PS.3 | AI model inventory | DVC, MLflow | [AI Release Evidence and Inventory, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-release-evidence-and-inventory/#ai-security-requirements-and-open-source-tooling) |
| AI-2-11 | AI | Phase 2 (Build and Deploy) | NIST SSDF PS.1, PS.3 | Prompt and agent configuration tracking | Git, DVC | [AI Release Evidence and Inventory, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-release-evidence-and-inventory/#ai-security-requirements-and-open-source-tooling) |
| AI-2-12 | AI | Phase 2 (Build and Deploy) | NIST SSDF PS.3 | AI dependency relationships | CycloneDX, GUAC | [AI Release Evidence and Inventory, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-release-evidence-and-inventory/#ai-security-requirements-and-open-source-tooling) |
| AI-2-13 | AI | Phase 2 (Build and Deploy) | NIST SSDF PS.2 | Artifact integrity evidence | Sigstore Cosign, OpenSSF Model Signing | [AI Release Evidence and Inventory, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-release-evidence-and-inventory/#ai-security-requirements-and-open-source-tooling) |
| AI-2-14 | AI | Phase 2 (Build and Deploy) | NIST SSDF PS.2, PS.3 | Build provenance | SLSA, in-toto | [AI Release Evidence and Inventory, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-release-evidence-and-inventory/#ai-security-requirements-and-open-source-tooling) |
| AI-2-15 | AI | Phase 2 (Build and Deploy) | NIST SSDF PW.8 | AI security evaluation evidence | Promptfoo, Inspect AI | [AI Release Evidence and Inventory, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-release-evidence-and-inventory/#ai-security-requirements-and-open-source-tooling) |
| AI-2-16 | AI | Phase 2 (Build and Deploy) | NIST SSDF PO.3, PS.3 | Deployment evidence | Argo CD, Flux | [AI Release Evidence and Inventory, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-release-evidence-and-inventory/#ai-security-requirements-and-open-source-tooling) |
| AI-2-17 | AI | Phase 2 (Build and Deploy) | NIST SSDF RV.1, RV.2 | Vulnerability traceability | OSV, GUAC, Ortelius | [AI Release Evidence and Inventory, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-release-evidence-and-inventory/#ai-security-requirements-and-open-source-tooling) |
| AI-2-18 | AI | Phase 2 (Build and Deploy) | OWASP LLM01 | Prompt injection testing | Promptfoo, Garak | [AI Security Testing and Red Teaming, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-security-testing-and-red-teaming/#ai-security-requirements-and-open-source-tooling) |
| AI-2-19 | AI | Phase 2 (Build and Deploy) | OWASP LLM02 | Sensitive information disclosure testing | Promptfoo, Microsoft Presidio | [AI Security Testing and Red Teaming, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-security-testing-and-red-teaming/#ai-security-requirements-and-open-source-tooling) |
| AI-2-20 | AI | Phase 2 (Build and Deploy) | OWASP LLM05 | Improper output handling | OWASP ZAP, Semgrep | [AI Security Testing and Red Teaming, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-security-testing-and-red-teaming/#ai-security-requirements-and-open-source-tooling) |
| AI-2-21 | AI | Phase 2 (Build and Deploy) | OWASP LLM06 | Excessive agency testing | Inspect AI, Promptfoo | [AI Security Testing and Red Teaming, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-security-testing-and-red-teaming/#ai-security-requirements-and-open-source-tooling) |
| AI-2-22 | AI | Phase 2 (Build and Deploy) | OWASP LLM08 | RAG and retrieval security testing | Garak, Promptfoo | [AI Security Testing and Red Teaming, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-security-testing-and-red-teaming/#ai-security-requirements-and-open-source-tooling) |
| AI-2-23 | AI | Phase 2 (Build and Deploy) | OWASP LLM10 | Resource consumption testing | k6, Locust | [AI Security Testing and Red Teaming, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-security-testing-and-red-teaming/#ai-security-requirements-and-open-source-tooling) |
| AI-2-24 | AI | Phase 2 (Build and Deploy) | NIST SSDF PW.8; NIST AI RMF MEASURE | Automated security evaluation | Inspect AI, Promptfoo | [AI Security Testing and Red Teaming, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-security-testing-and-red-teaming/#ai-security-requirements-and-open-source-tooling) |
| AI-2-25 | AI | Phase 2 (Build and Deploy) | NIST SSDF PW.8, RV.2 | Security regression testing | Jenkins, Tekton | [AI Security Testing and Red Teaming, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-security-testing-and-red-teaming/#ai-security-requirements-and-open-source-tooling) |
| AI-2-26 | AI | Phase 2 (Build and Deploy) | NIST SSDF PO.1, PW.8 | Security release gates | Open Policy Agent, Conftest | [AI Security Testing and Red Teaming, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-security-testing-and-red-teaming/#ai-security-requirements-and-open-source-tooling) |
| AI-2-27 | AI | Phase 2 (Build and Deploy) | NIST SSDF PW.7 | Static code security analysis | Semgrep, Bandit | [AI-Generated Code Validation, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-generated-code-validation/#ai-security-requirements-and-open-source-tooling) |
| AI-2-28 | AI | Phase 2 (Build and Deploy) | NIST SSDF PW.4, PW.7 | Dependency vulnerability scanning | OSV-Scanner, Trivy | [AI-Generated Code Validation, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-generated-code-validation/#ai-security-requirements-and-open-source-tooling) |
| AI-2-29 | AI | Phase 2 (Build and Deploy) | NIST SSDF PW.5, PW.7 | Secrets detection | Gitleaks, detect-secrets | [AI-Generated Code Validation, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-generated-code-validation/#ai-security-requirements-and-open-source-tooling) |
| AI-2-30 | AI | Phase 2 (Build and Deploy) | NIST SSDF PW.8 | Automated security and regression testing | pytest, OWASP ZAP | [AI-Generated Code Validation, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-generated-code-validation/#ai-security-requirements-and-open-source-tooling) |
| AI-2-31 | AI | Phase 2 (Build and Deploy) | NIST SSDF PW.8 | Dependency compatibility validation | Jenkins, Tekton | [AI-Generated Code Validation, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-generated-code-validation/#ai-security-requirements-and-open-source-tooling) |
| AI-2-32 | AI | Phase 2 (Build and Deploy) | NIST SSDF PO.1, PW.7 | Security policy enforcement | Open Policy Agent, Conftest | [AI-Generated Code Validation, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-generated-code-validation/#ai-security-requirements-and-open-source-tooling) |
| AI-2-33 | AI | Phase 2 (Build and Deploy) | NIST SSDF PS.2 | Artifact integrity | Sigstore Cosign, in-toto | [AI-Generated Code Validation, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-generated-code-validation/#ai-security-requirements-and-open-source-tooling) |
| AI-2-34 | AI | Phase 2 (Build and Deploy) | NIST SSDF PW.7, RV.2 | Failed validation and remediation tracking | DefectDojo, Jenkins | [AI-Generated Code Validation, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/ai-generated-code-validation/#ai-security-requirements-and-open-source-tooling) |
| AI-2-35 | AI | Phase 2 (Build and Deploy) | NIST SSDF PO.5; OWASP LLM06 | Workload identity and authentication | SPIRE, Keycloak | [Secure AI Deployment, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/secure-ai-deployment/#ai-security-requirements-and-open-source-tooling) |
| AI-2-36 | AI | Phase 2 (Build and Deploy) | NIST SSDF PO.5; OWASP LLM06 | Least-privilege authorization | Open Policy Agent, Casbin | [Secure AI Deployment, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/secure-ai-deployment/#ai-security-requirements-and-open-source-tooling) |
| AI-2-37 | AI | Phase 2 (Build and Deploy) | NIST SSDF PO.5 | Secrets management | SOPS, External Secrets Operator | [Secure AI Deployment, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/secure-ai-deployment/#ai-security-requirements-and-open-source-tooling) |
| AI-2-38 | AI | Phase 2 (Build and Deploy) | NIST SSDF PO.5 | Workload isolation | Kubernetes, gVisor | [Secure AI Deployment, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/secure-ai-deployment/#ai-security-requirements-and-open-source-tooling) |
| AI-2-39 | AI | Phase 2 (Build and Deploy) | OWASP LLM06 | Agent tool authorization | Open Policy Agent, Kyverno | [Secure AI Deployment, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/secure-ai-deployment/#ai-security-requirements-and-open-source-tooling) |
| AI-2-40 | AI | Phase 2 (Build and Deploy) | NIST SSDF PS.2 | Deployment artifact verification | Sigstore Cosign, Kyverno | [Secure AI Deployment, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/secure-ai-deployment/#ai-security-requirements-and-open-source-tooling) |
| AI-2-41 | AI | Phase 2 (Build and Deploy) | NIST SSDF PO.5 | Network access restrictions | Cilium, Kubernetes NetworkPolicy | [Secure AI Deployment, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/secure-ai-deployment/#ai-security-requirements-and-open-source-tooling) |
| AI-2-42 | AI | Phase 2 (Build and Deploy) | NIST SSDF PO.1, PS.2 | Deployment authorization | Open Policy Agent, Argo CD | [Secure AI Deployment, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/secure-ai-deployment/#ai-security-requirements-and-open-source-tooling) |
| AI-2-43 | AI | Phase 2 (Build and Deploy) | NIST SSDF PO.3, PS.1 | Deployment traceability | Argo CD, Flux | [Secure AI Deployment, Phase 2](https://cybersecurity.cd.foundation/docs/ai/phase-2/secure-ai-deployment/#ai-security-requirements-and-open-source-tooling) |
| AI-3-01 | AI | Phase 3 (Post Deployment) | NIST AI RMF MEASURE, MANAGE | Agent activity observability | OpenTelemetry, Jaeger | [AI Agent Activity Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-agent-activity-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-02 | AI | Phase 3 (Post Deployment) | NIST CSF PR.AA; OWASP LLM06 | Agent identity and access monitoring | Keycloak, Open Policy Agent | [AI Agent Activity Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-agent-activity-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-03 | AI | Phase 3 (Post Deployment) | OWASP LLM06 | Agent tool execution monitoring | OpenTelemetry, Falco | [AI Agent Activity Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-agent-activity-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-04 | AI | Phase 3 (Post Deployment) | OWASP LLM01, LLM06 | Agent instruction manipulation detection | Promptfoo, Garak | [AI Agent Activity Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-agent-activity-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-05 | AI | Phase 3 (Post Deployment) | NIST CSF DE.CM | Suspicious process execution detection | Falco, Tetragon | [AI Agent Activity Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-agent-activity-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-06 | AI | Phase 3 (Post Deployment) | NIST CSF PR.AA | Agent authorization policy enforcement | Open Policy Agent, Casbin | [AI Agent Activity Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-agent-activity-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-07 | AI | Phase 3 (Post Deployment) | NIST CSF DE.AE | Agent activity correlation | OpenSearch, Wazuh | [AI Agent Activity Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-agent-activity-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-08 | AI | Phase 3 (Post Deployment) | NIST CSF RS.MI | Agent containment | Kubernetes, Keycloak | [AI Agent Activity Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-agent-activity-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-09 | AI | Phase 3 (Post Deployment) | NIST AI RMF MANAGE | Agent activity auditing | OpenTelemetry, OpenSearch | [AI Agent Activity Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-agent-activity-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-10 | AI | Phase 3 (Post Deployment) | NIST CSF DE.CM, DE.AE | AI security incident detection | Falco, Wazuh | [AI Incident Response and Recovery, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-incident-response-and-recovery/#ai-security-requirements-and-open-source-tooling) |
| AI-3-11 | AI | Phase 3 (Post Deployment) | NIST CSF RS.AN | AI incident investigation | OpenSearch, OpenTelemetry | [AI Incident Response and Recovery, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-incident-response-and-recovery/#ai-security-requirements-and-open-source-tooling) |
| AI-3-12 | AI | Phase 3 (Post Deployment) | NIST CSF ID.AM, RS.AN | Affected AI asset identification | Ortelius, GUAC | [AI Incident Response and Recovery, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-incident-response-and-recovery/#ai-security-requirements-and-open-source-tooling) |
| AI-3-13 | AI | Phase 3 (Post Deployment) | NIST CSF RS.AN | Security evidence preservation | OpenSearch, Velociraptor | [AI Incident Response and Recovery, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-incident-response-and-recovery/#ai-security-requirements-and-open-source-tooling) |
| AI-3-14 | AI | Phase 3 (Post Deployment) | NIST CSF RS.MI | Agent and workload containment | Kubernetes, Cilium | [AI Incident Response and Recovery, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-incident-response-and-recovery/#ai-security-requirements-and-open-source-tooling) |
| AI-3-15 | AI | Phase 3 (Post Deployment) | NIST CSF PR.AA, RS.MI | Credential and permission revocation | Keycloak, Open Policy Agent | [AI Incident Response and Recovery, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-incident-response-and-recovery/#ai-security-requirements-and-open-source-tooling) |
| AI-3-16 | AI | Phase 3 (Post Deployment) | NIST CSF RC.RP | Trusted artifact recovery | Argo CD, Flux | [AI Incident Response and Recovery, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-incident-response-and-recovery/#ai-security-requirements-and-open-source-tooling) |
| AI-3-17 | AI | Phase 3 (Post Deployment) | NIST CSF RC.RP | Recovery validation | Jenkins, Promptfoo | [AI Incident Response and Recovery, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-incident-response-and-recovery/#ai-security-requirements-and-open-source-tooling) |
| AI-3-18 | AI | Phase 3 (Post Deployment) | NIST CSF RS.MA, RS.AN | Incident coordination and tracking | DFIR-IRIS, Gitea | [AI Incident Response and Recovery, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-incident-response-and-recovery/#ai-security-requirements-and-open-source-tooling) |
| AI-3-19 | AI | Phase 3 (Post Deployment) | NIST CSF ID.IM | Continuous security improvement | Gitea, Open Policy Agent | [AI Incident Response and Recovery, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-incident-response-and-recovery/#ai-security-requirements-and-open-source-tooling) |
| AI-3-20 | AI | Phase 3 (Post Deployment) | NIST AI RMF MEASURE, MANAGE | AI application runtime observability | OpenTelemetry, Prometheus | [AI Runtime Security Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-runtime-security-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-21 | AI | Phase 3 (Post Deployment) | OWASP LLM01 | Prompt injection monitoring | Promptfoo, Garak | [AI Runtime Security Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-runtime-security-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-22 | AI | Phase 3 (Post Deployment) | OWASP LLM02 | Sensitive information exposure detection | Microsoft Presidio, OpenTelemetry | [AI Runtime Security Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-runtime-security-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-23 | AI | Phase 3 (Post Deployment) | OWASP LLM05, LLM06 | Suspicious tool execution | Falco, Tetragon | [AI Runtime Security Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-runtime-security-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-24 | AI | Phase 3 (Post Deployment) | OWASP LLM10 | Resource abuse monitoring | Prometheus, Grafana | [AI Runtime Security Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-runtime-security-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-25 | AI | Phase 3 (Post Deployment) | NIST CSF DE.CM | Continuous infrastructure monitoring | Falco, Wazuh | [AI Runtime Security Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-runtime-security-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-26 | AI | Phase 3 (Post Deployment) | NIST CSF DE.AE | Security event correlation | OpenSearch, Wazuh | [AI Runtime Security Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-runtime-security-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-27 | AI | Phase 3 (Post Deployment) | NIST AI RMF MANAGE | Runtime policy enforcement | Open Policy Agent, Kyverno | [AI Runtime Security Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-runtime-security-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-28 | AI | Phase 3 (Post Deployment) | NIST CSF DE.CM, RS.AN | Security investigation and evidence | OpenTelemetry, OpenSearch | [AI Runtime Security Monitoring, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-runtime-security-monitoring/#ai-security-requirements-and-open-source-tooling) |
| AI-3-29 | AI | Phase 3 (Post Deployment) | NIST SSDF RV.1 | Vulnerability identification | OSV, Trivy | [AI-Assisted Vulnerability Remediation, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-assisted-vulnerability-remediation/#ai-security-requirements-and-open-source-tooling) |
| AI-3-30 | AI | Phase 3 (Post Deployment) | NIST SSDF RV.1; NIST CSF ID.RA | Affected deployment identification | Ortelius, GUAC | [AI-Assisted Vulnerability Remediation, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-assisted-vulnerability-remediation/#ai-security-requirements-and-open-source-tooling) |
| AI-3-31 | AI | Phase 3 (Post Deployment) | NIST SSDF RV.2 | AI-assisted remediation analysis | Aider, OpenHands | [AI-Assisted Vulnerability Remediation, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-assisted-vulnerability-remediation/#ai-security-requirements-and-open-source-tooling) |
| AI-3-32 | AI | Phase 3 (Post Deployment) | NIST SSDF RV.2 | Dependency upgrade preparation | Renovate, Aider | [AI-Assisted Vulnerability Remediation, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-assisted-vulnerability-remediation/#ai-security-requirements-and-open-source-tooling) |
| AI-3-33 | AI | Phase 3 (Post Deployment) | NIST SSDF PW.7, PW.8 | Independent remediation validation | Jenkins, Semgrep, Trivy | [AI-Assisted Vulnerability Remediation, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-assisted-vulnerability-remediation/#ai-security-requirements-and-open-source-tooling) |
| AI-3-34 | AI | Phase 3 (Post Deployment) | NIST SSDF RV.2 | Unsafe remediation detection | Jenkins, Open Policy Agent | [AI-Assisted Vulnerability Remediation, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-assisted-vulnerability-remediation/#ai-security-requirements-and-open-source-tooling) |
| AI-3-35 | AI | Phase 3 (Post Deployment) | NIST SSDF RV.2 | Unresolved vulnerability tracking | Gitea, DefectDojo | [AI-Assisted Vulnerability Remediation, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-assisted-vulnerability-remediation/#ai-security-requirements-and-open-source-tooling) |
| AI-3-36 | AI | Phase 3 (Post Deployment) | NIST SSDF PO.1, PW.7 | Remediation authorization | Gitea, Open Policy Agent | [AI-Assisted Vulnerability Remediation, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-assisted-vulnerability-remediation/#ai-security-requirements-and-open-source-tooling) |
| AI-3-37 | AI | Phase 3 (Post Deployment) | NIST SSDF RV.2 | Post-deployment remediation verification | Trivy, Ortelius | [AI-Assisted Vulnerability Remediation, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-assisted-vulnerability-remediation/#ai-security-requirements-and-open-source-tooling) |
| AI-3-38 | AI | Phase 3 (Post Deployment) | NIST SSDF RV.3 | Remediation effectiveness analysis | DefectDojo, Gitea | [AI-Assisted Vulnerability Remediation, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/ai-assisted-vulnerability-remediation/#ai-security-requirements-and-open-source-tooling) |
| AI-3-39 | AI | Phase 3 (Post Deployment) | NIST SSDF PS.3; NIST CSF ID.AM | Deployed AI component inventory | Syft, CycloneDX | [Continuous AI Vulnerability Management, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/continuous-ai-vulnerability-management/#software-vulnerability-management-requirements-and-open-source-tooling) |
| AI-3-40 | AI | Phase 3 (Post Deployment) | NIST SSDF RV.1 | Continuous vulnerability intelligence | OSV, OSV-Scanner | [Continuous AI Vulnerability Management, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/continuous-ai-vulnerability-management/#software-vulnerability-management-requirements-and-open-source-tooling) |
| AI-3-41 | AI | Phase 3 (Post Deployment) | NIST SSDF RV.1; NIST CSF ID.RA | Deployed vulnerability correlation | Ortelius, GUAC | [Continuous AI Vulnerability Management, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/continuous-ai-vulnerability-management/#software-vulnerability-management-requirements-and-open-source-tooling) |
| AI-3-42 | AI | Phase 3 (Post Deployment) | NIST SSDF RV.1 | Container and dependency vulnerability assessment | Trivy, Grype | [Continuous AI Vulnerability Management, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/continuous-ai-vulnerability-management/#software-vulnerability-management-requirements-and-open-source-tooling) |
| AI-3-43 | AI | Phase 3 (Post Deployment) | NIST CSF ID.RA | Vulnerability prioritization | OSV, DefectDojo | [Continuous AI Vulnerability Management, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/continuous-ai-vulnerability-management/#software-vulnerability-management-requirements-and-open-source-tooling) |
| AI-3-44 | AI | Phase 3 (Post Deployment) | NIST SSDF PS.3, RV.1 | Affected application identification | Ortelius, GUAC | [Continuous AI Vulnerability Management, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/continuous-ai-vulnerability-management/#software-vulnerability-management-requirements-and-open-source-tooling) |
| AI-3-45 | AI | Phase 3 (Post Deployment) | NIST SSDF RV.2 | Remediation tracking | DefectDojo, Gitea | [Continuous AI Vulnerability Management, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/continuous-ai-vulnerability-management/#software-vulnerability-management-requirements-and-open-source-tooling) |
| AI-3-46 | AI | Phase 3 (Post Deployment) | NIST SSDF RV.2 | Remediation verification | Trivy, Ortelius | [Continuous AI Vulnerability Management, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/continuous-ai-vulnerability-management/#software-vulnerability-management-requirements-and-open-source-tooling) |
| AI-3-47 | AI | Phase 3 (Post Deployment) | OWASP LLM01; NIST AI RMF MEASURE | Prompt injection risk assessment | Promptfoo, Garak | [Continuous AI Vulnerability Management, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/continuous-ai-vulnerability-management/#ai-behavioral-risk-management-requirements-and-open-source-tooling) |
| AI-3-48 | AI | Phase 3 (Post Deployment) | OWASP LLM02; NIST AI RMF MEASURE | Sensitive information disclosure | Microsoft Presidio, Promptfoo | [Continuous AI Vulnerability Management, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/continuous-ai-vulnerability-management/#ai-behavioral-risk-management-requirements-and-open-source-tooling) |
| AI-3-49 | AI | Phase 3 (Post Deployment) | OWASP LLM05 | Unsafe output handling | Semgrep, OWASP ZAP | [Continuous AI Vulnerability Management, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/continuous-ai-vulnerability-management/#ai-behavioral-risk-management-requirements-and-open-source-tooling) |
| AI-3-50 | AI | Phase 3 (Post Deployment) | OWASP LLM06; NIST AI RMF MANAGE | Excessive agency and agent permissions | Open Policy Agent, Promptfoo | [Continuous AI Vulnerability Management, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/continuous-ai-vulnerability-management/#ai-behavioral-risk-management-requirements-and-open-source-tooling) |
| AI-3-51 | AI | Phase 3 (Post Deployment) | OWASP LLM08; NIST AI RMF MEASURE | Retrieval and vector security | Promptfoo, Garak | [Continuous AI Vulnerability Management, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/continuous-ai-vulnerability-management/#ai-behavioral-risk-management-requirements-and-open-source-tooling) |
| AI-3-52 | AI | Phase 3 (Post Deployment) | NIST AI RMF MEASURE, MANAGE | Continuous AI security evaluation | Inspect AI, Promptfoo | [Continuous AI Vulnerability Management, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/continuous-ai-vulnerability-management/#ai-behavioral-risk-management-requirements-and-open-source-tooling) |
| AI-3-53 | AI | Phase 3 (Post Deployment) | NIST AI RMF MANAGE; NIST CSF DE.CM | AI runtime security monitoring | OpenTelemetry, Falco | [Continuous AI Vulnerability Management, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/continuous-ai-vulnerability-management/#ai-behavioral-risk-management-requirements-and-open-source-tooling) |
| AI-3-54 | AI | Phase 3 (Post Deployment) | NIST AI RMF MANAGE | AI behavioral risk tracking | DefectDojo, Gitea | [Continuous AI Vulnerability Management, Phase 3](https://cybersecurity.cd.foundation/docs/ai/phase-3/continuous-ai-vulnerability-management/#ai-behavioral-risk-management-requirements-and-open-source-tooling) |
<!-- END GENERATED: ai -->

## Tools index

<!-- BEGIN GENERATED: tools -->
| Tool name | Links in guide | Row IDs |
| --- | --- | --- |
| + Rekor | [+ Rekor](https://www.sigstore.dev/) | SSDF-2-PS.3 |
| Access Permissions on GitHub | [Access Permissions on GitHub](https://docs.github.com/en/get-started/learning-about-github/access-permissions-on-github/) | SSDF-1-PS.3 |
| AI SBOM Generator | [AI SBOM Generator](https://github.com/aetheris-ai/aibom-generator/) | SSDF-1-PS.3 |
| AIDE | [AIDE](https://aide.github.io/) | SSDF-3-PW.5 |
| AIDE (Advanced Intrusion Detection Environment) | [AIDE (Advanced Intrusion Detection Environment)](https://aide.github.io/) | SSDF-3-PS.1, SSDF-3-PS.2, SSDF-3-PS.3 |
| Aider | [Aider](https://github.com/Aider-AI/aider) | AI-3-31, AI-3-32 |
| Allstar | [Allstar](https://openssf.org/projects/allstar/) | SSDF-1-PW.4, SSDF-2-PW.4 |
| Allstar (by OpenSSF) | [Allstar (by OpenSSF)](https://github.com/ossf/allstar) | SSDF-2-RV.3 |
| Ansible | [Ansible](https://github.com/ansible/ansible-examples) | SSDF-3-PW.9 |
| AOSP Build System | [AOSP Build System](https://source.android.com) | SSDF-2-PW.6 |
| aoss-verifier | [aoss-verifier](https://github.com/google/aoss-verifier/) | SSDF-1-PS.3 |
| Apache Infrastructure Signing Releases | [Apache Infrastructure Signing Releases](https://infra.apache.org/release-signing.html/) | SSDF-1-PS.2 |
| Apache Maven | [Apache Maven](https://maven.apache.org) | SSDF-2-PW.6 |
| Apko (Chainguard) | [Apko (Chainguard)](https://github.com/chainguard-dev/apko) | SSDF-2-PW.1 |
| Aqua Trivy | [Aqua Trivy](https://trivy.dev/latest/) | SSDF-1-PW.4 |
| AquaSec Trivy | [AquaSec Trivy](https://www.aquasec.com/products/trivy/) | SSDF-1-PW.4, SSDF-2-PW.4 |
| Arachni | [Arachni](https://github.com/Arachni/arachni) | SSDF-1-PW.5, SSDF-2-PW.5 |
| Argo CD | [Argo CD](https://argo-cd.readthedocs.io/en/stable/user-guide/ci_automation/), [Argo CD](https://argo-cd.readthedocs.io/) | SSDF-1-PO.3, SSDF-2-PO.2, SSDF-2-PO.3, SSDF-2-PO.5, CRA-2-04, CRA-3-03, CRA-3-16, CRA-3-19, AI-2-16, AI-2-42, AI-2-43, AI-3-16 |
| Argo Rollouts | [Argo Rollouts](https://argoproj.github.io/rollouts/) | SSDF-3-PW.6 |
| ArgoCD | [ArgoCD](https://argo-cd.readthedocs.io/en/stable/) | SSDF-3-PO.2 |
| ArtifactHub | [ArtifactHub](https://artifacthub.io/) | SSDF-1-PW.4, SSDF-2-PW.4 |
| Artifactory Community Edition | [Artifactory Community Edition](https://jfrog.com/community/download-artifactory-oss/) | SSDF-2-PW.5 |
| Audit Logs | [Audit Logs](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization), [Audit Logs](https://docs.gitlab.com/user/compliance/audit_events/) | SSDF-1-PO.4 |
| Auditbeat | [Auditbeat](https://www.elastic.co/beats/auditbeat) | SSDF-2-PO.2, SSDF-2-PO.3, SSDF-2-PO.5 |
| AuditD | [AuditD](https://github.com/Neo23x0/auditd), [AuditD](https://www.redhat.com/en/blog/configure-linux-auditing-auditd) | SSDF-3-PO.4, SSDF-3-PS.2, SSDF-3-PW.1 |
| Backblaze B2 / Rclone (OSS integration) | [Backblaze B2 / Rclone (OSS integration)](https://rclone.org/) | SSDF-2-PS.3 |
| Backstage | [Backstage](https://www.cncf.io/projects/backstage/) | SSDF-3-PO.2 |
| Backstage Software Templates | [Backstage Software Templates](https://backstage.io/docs/features/software-templates/) | SSDF-1-PO.3 |
| Bandit | [Bandit](https://bandit.readthedocs.io/en/latest/), [Bandit](https://github.com/PyCQA/bandit) | SSDF-2-PW.6, SSDF-2-RV.1, AI-1-25, AI-2-27 |
| Bandit (for Python) | [Bandit (for Python)](https://bandit.readthedocs.io/) | SSDF-2-PO.4 |
| Bandit (Python) | [Bandit (Python)](https://bandit.readthedocs.io), [Bandit (Python)](https://bandit.readthedocs.io/) | SSDF-1-PW.8, SSDF-1-RV.1, SSDF-1-RV.3 |
| Bandit for Python | [Bandit for Python](https://github.com/PyCQA/bandit) | SSDF-1-PW.4, SSDF-1-PW.5, SSDF-1-PW.7, SSDF-2-PW.4, SSDF-2-PW.5, SSDF-2-PW.7 |
| Bazel | [Bazel](https://bazel.build/external/overview), [Bazel](https://bazel.build/), [Bazel](https://bazel.build) | SSDF-1-PO.3, SSDF-2-PS.1, SSDF-2-PW.1, SSDF-2-PW.6 |
| Bitbucket | [Bitbucket](https://bitbucket.org/) | SSDF-1-PS.1 |
| bomctl | [bomctl](https://openssf.org/projects/bomctl/) | SSDF-1-PS.3 |
| Bouncy Castle | [Bouncy Castle](https://www.bouncycastle.org/) | SSDF-2-PW.1 |
| Brakeman | [Brakeman](https://brakemanscanner.org/), [Brakeman](https://github.com/cookpad/brakeman-linter-action) | SSDF-1-PW.4, SSDF-2-PW.4, SSDF-2-PW.6 |
| Brakeman (Rails) | [Brakeman (Rails)](https://brakemanscanner.org/) | SSDF-1-RV.1, SSDF-1-RV.3 |
| Bugzilla | [Bugzilla](https://www.bugzilla.org/) | SSDF-1-PO.3 |
| CAIRIS | [CAIRIS](https://cairis.org/index.html) | SSDF-1-PW.1, SSDF-2-PW.1 |
| Cargo | [Cargo](https://crates.io/) | SSDF-1-PO.3 |
| Cartography | [Cartography](https://github.com/lyft/cartography) | SSDF-2-PW.2 |
| Casbin | [Casbin](https://casbin.org/) | AI-1-02, AI-1-40, AI-2-36, AI-3-06 |
| CDF CDEvents | [CDF CDEvents](https://cdevents.dev/) | SSDF-1-PO.3 |
| Chainguard Apko | [Chainguard Apko](https://github.com/chainguard-dev/apko) | SSDF-2-PW.9 |
| Checkmarx KICS | [Checkmarx KICS](https://kics.io), [Checkmarx KICS](https://github.com/Checkmarx/kics) | SSDF-1-PW.7, SSDF-1-PW.8, SSDF-2-PW.7 |
| Checkov | [Checkov](https://www.checkov.io/), [Checkov](https://www.checkov.io) | SSDF-1-PW.2, SSDF-1-RV.3, SSDF-2-PO.1, SSDF-2-PW.2, SSDF-2-PW.9, CRA-1-06, CRA-2-10 |
| Checkovn | [Checkovn](https://www.checkov.io) | SSDF-2-PW.4 |
| Cilium | [Cilium](https://cilium.io/) | AI-2-41, AI-3-14 |
| CIS-CAT Lite | [CIS-CAT Lite](https://cisecurity.org/cis-cat-lite), [CIS-CAT Lite](https://cisecurity.org/cis-cat-lite/) | SSDF-2-PW.4, SSDF-2-PW.8, SSDF-2-PW.9 |
| Clair | [Clair](https://clairproject.org/), [Clair](https://github.com/quay/clair), [Clair](https://quay.github.io/clair/), [Clair](https://github.com/quay/clair/), [Clair](https://github.com/quay/claircore) | SSDF-1-PS.3, SSDF-1-PW.2, SSDF-1-PW.4, SSDF-2-PO.1, SSDF-2-PO.3, SSDF-2-PW.2, SSDF-2-PW.4, SSDF-2-PW.5, SSDF-3-PO.3, SSDF-3-PW.4, SSDF-3-PW.5 |
| CodeQL | [CodeQL](https://codeql.github.com/), [CodeQL](https://codeql.github.com) | SSDF-1-RV.1, SSDF-2-PW.7, SSDF-2-RV.3 |
| Codeql | [Codeql](https://codeql.github.com/) | SSDF-1-RV.3 |
| conda-lock | [conda-lock](https://github.com/conda/conda-lock/) | SSDF-1-PO.3 |
| Conforma | [Conforma](https://conforma.dev/) | SSDF-2-PO.1 |
| Conftest | [Conftest](https://www.conftest.dev/) | SSDF-1-RV.1, SSDF-2-PO.1, AI-1-04, AI-1-30, AI-1-39, AI-1-41, AI-2-26, AI-2-32 |
| Connaisseur | [Connaisseur](https://github.com/sse-secure-systems/connaisseur) | SSDF-2-PS.1, SSDF-2-PS.2, SSDF-2-PS.3 |
| Cosign Attest | [Cosign Attest](https://github.com/sigstore/cosign/) | SSDF-3-PS.3 |
| Cosign Sigstore | [Cosign Sigstore](https://docs.sigstore.dev/cosign/) | SSDF-2-PS.2, SSDF-3-PS.1 |
| cosign Sigstore | [cosign Sigstore](https://docs.sigstore.dev/cosign/) | SSDF-2-PS.1 |
| Cppcheck | [Cppcheck](http://cppcheck.sourceforge.net) | SSDF-1-PW.8 |
| Cppcheck for C++ | [Cppcheck for C++](https://github.com/danmar/cppcheck) | SSDF-1-PW.7, SSDF-2-PW.7 |
| CSAF | [CSAF](https://oasis-open.github.io/csaf-documentation/) | CRA-3-24, CRA-3-29 |
| Cucumber | [Cucumber](https://cucumber.io/) | SSDF-1-PW.4, SSDF-2-PW.4 |
| cve-bin-tool | [cve-bin-tool](https://github.com/intel/cve-bin-tool) | SSDF-2-RV.1 |
| CVSS Calculator (FIRST) | [CVSS Calculator (FIRST)](https://www.first.org/cvss/calculator/) | SSDF-2-RV.2 |
| cwe-checker | [cwe-checker](https://github.com/fkie-cad/cwe_checker) | SSDF-2-RV.3 |
| CycloneDX | [CycloneDX](https://cyclonedx.org/) | SSDF-1-PS.3, SSDF-1-PW.4, SSDF-2-PW.4, CRA-1-13, CRA-2-12, CRA-2-15, CRA-2-16, CRA-2-17, CRA-2-18, CRA-2-21, CRA-3-06, AI-1-23, AI-1-31, AI-2-05, AI-2-09, AI-2-12, AI-3-39 |
| CycloneDX BOM Portal (OSS) | [CycloneDX BOM Portal (OSS)](https://cyclonedx.org/capabilities/bomlink/) | SSDF-3-PS.3 |
| Danger JC | [Danger JC](https://danger.systems/js/) | SSDF-1-PW.7 |
| Danger JS | [Danger JS](https://danger.systems/js/) | SSDF-2-PW.7 |
| DefectDojo | [DefectDojo](https://www.defectdojo.org/), [DefectDojo](https://www.defectdojo.org), [DefectDojo](https://github.com/DefectDojo/django-DefectDojo), [DefectDojo](https://defectdojo.com/community), [DefectDojo](https://defectdojo.com/) | SSDF-1-RV.3, SSDF-2-PO.4, SSDF-2-PW.7, SSDF-2-RV.2, SSDF-2-RV.3, SSDF-3-PO.1, SSDF-3-PO.2, SSDF-3-PO.3, SSDF-3-PO.4, SSDF-3-PW.2, SSDF-3-PW.4, SSDF-3-PW.5, SSDF-3-PW.6, SSDF-3-PW.7, SSDF-3-RV.1, SSDF-3-RV.2, SSDF-3-RV.3, CRA-1-03, CRA-1-16, CRA-1-18, CRA-1-20, CRA-2-11, CRA-2-19, CRA-3-02, CRA-3-05, CRA-3-09, CRA-3-12, CRA-3-13, CRA-3-22, CRA-3-25, CRA-3-27, CRA-3-28, AI-1-14, AI-2-34, AI-3-35, AI-3-38, AI-3-43, AI-3-45, AI-3-54 |
| Dependabot | [Dependabot](https://github.com/dependabot) | SSDF-1-PW.2, SSDF-1-PW.4, SSDF-2-PW.2 |
| Dependency Track | [Dependency Track](https://github.com/DependencyTrack/dependency-track), [Dependency Track](https://dependencytrack.org) | SSDF-3-PS.3, SSDF-3-RV.3 |
| Dependency-Track | [Dependency-Track](https://dependencytrack.org/), [Dependency-Track](https://github.com/DependencyTrack/dependency-track) | SSDF-1-PS.3, SSDF-1-RV.2, SSDF-1-RV.3, SSDF-2-RV.3 |
| detect-secrets | [detect-secrets](https://github.com/Yelp/detect-secrets) | AI-1-29, AI-1-38, AI-2-29 |
| DevSec Hardening Framework | [DevSec Hardening Framework](https://github.com/dev-sec) | SSDF-2-PW.4, SSDF-2-PW.9 |
| Dex | [Dex](https://dexidp.io/) | SSDF-2-PO.2 |
| DFIR-IRIS | [DFIR-IRIS](https://github.com/dfir-iris/iris-web) | AI-3-18 |
| Disclose.io templates | [Disclose.io templates](https://disclose.io) | SSDF-2-RV.1 |
| Dogtag Certificate System | [Dogtag Certificate System](https://www.dogtagpki.org/) | SSDF-1-PS.2 |
| DotNet.ReproducibleBuilds | [DotNet.ReproducibleBuilds](https://www.nuget.org/packages/DotNet.ReproducibleBuilds/) | SSDF-1-PO.3 |
| DVC | [DVC](https://dvc.org/) | AI-1-17, AI-1-19, AI-1-23, AI-1-24, AI-2-06, AI-2-10, AI-2-11 |
| Eclipse | [Eclipse](https://eclipseide.org/) | SSDF-1-PW.4 |
| EJBCA Community | [EJBCA Community](https://www.ejbca.org/) | SSDF-1-PS.2 |
| EPSS (Exploit Prediction Scoring System) | [EPSS (Exploit Prediction Scoring System)](https://www.first.org/epss/) | SSDF-2-RV.2 |
| ESLint | [ESLint](https://eslint.org/) | SSDF-1-PW.2, SSDF-2-PW.2 |
| Ethereum Attestation Service (EAS) | [Ethereum Attestation Service (EAS)](https://attest.org/) | SSDF-2-PW.1 |
| External Secrets Operator | [External Secrets Operator](https://external-secrets.io/) | AI-1-03, AI-2-37 |
| Falco | [Falco](https://falco.org/), [Falco](https://github.com/falcosecurity/falco) | SSDF-2-PO.5, SSDF-2-RV.2, SSDF-3-PO.2, SSDF-3-PO.4, SSDF-3-PO.5, SSDF-3-PS.1, SSDF-3-PW.1, SSDF-3-PW.4, SSDF-3-PW.5, SSDF-3-PW.9, CRA-3-26, AI-1-07, AI-3-03, AI-3-05, AI-3-10, AI-3-23, AI-3-25, AI-3-53 |
| Falco (Runtime Security) | [Falco (Runtime Security)](https://falco.org) | SSDF-3-RV.2 |
| FindBugs | [FindBugs](https://findbugs.sourceforge.net/) | SSDF-1-PW.5, SSDF-2-PW.5 |
| FindSecBugs | [FindSecBugs](https://github.com/find-sec-bugs/find-sec-bugs), [FindSecBugs](https://find-sec-bugs.github.io), [FindSecBugs](https://spotbugs.github.io), [FindSecBugs](https://find-sec-bugs.github.io/) | SSDF-1-PW.7, SSDF-1-PW.8, SSDF-1-RV.3, SSDF-2-PW.6, SSDF-2-PW.7 |
| FindSecBugs (Java) | [FindSecBugs (Java)](https://find-sec-bugs.github.io/) | SSDF-1-RV.1 |
| Flux | [Flux](https://fluxcd.io/) | CRA-2-04, CRA-3-03, CRA-3-16, CRA-3-19, AI-2-16, AI-2-43, AI-3-16 |
| Flux CD | [Flux CD](https://fluxcd.io/) | SSDF-2-PO.2 |
| Fossa | [Fossa](https://fossa.com/product/open-source-vulnerability-management) | SSDF-2-PW.7 |
| FOSSA (Community Edition) | [FOSSA (Community Edition)](https://fossa.com/) | SSDF-1-PW.4, SSDF-2-PW.4 |
| Fossa Community Edition | [Fossa Community Edition](https://fossa.com/product/open-source-vulnerability-management) | SSDF-1-PW.7 |
| Garak | [Garak](https://github.com/NVIDIA/garak) | AI-1-13, AI-1-37, AI-2-18, AI-2-22, AI-3-04, AI-3-21, AI-3-47, AI-3-51 |
| Gerrit | [Gerrit](https://www.gerritcodereview.com/) | SSDF-1-PW.2, SSDF-2-PW.2 |
| Git | [Git](https://git-scm.com/) | SSDF-1-PS.1, SSDF-1-PW.4, SSDF-3-PO.2, SSDF-3-PW.4, SSDF-3-PW.9, AI-1-34, AI-1-35, AI-1-42, AI-2-11 |
| Git (Release Tagging) | [Git (Release Tagging)](https://git-scm.com/) | SSDF-2-PS.3 |
| Git LFS | [Git LFS](https://git-lfs.github.com/), [Git LFS](https://git-lfs.com/) | SSDF-2-PS.3, AI-1-17, AI-2-06 |
| Git signed commits/tags | [Git signed commits/tags](https://git-scm.com/) | SSDF-2-PS.1, SSDF-2-PS.2 |
| GitBucket | [GitBucket](https://gitbucket.github.io/) | SSDF-1-PS.1 |
| Gitea | [Gitea](https://gitea.com/), [Gitea](https://about.gitea.com/), [Gitea](https://gitea.io/) | SSDF-1-PS.1, SSDF-1-PW.4, SSDF-2-PO.2, SSDF-2-PW.4, AI-1-06, AI-1-34, AI-1-36, AI-1-42, AI-3-18, AI-3-19, AI-3-35, AI-3-36, AI-3-38, AI-3-45, AI-3-54 |
| GitHub | [GitHub](https://github.com/), [GitHub](https://github.com) | SSDF-1-PS.1, SSDF-2-PW.7, SSDF-3-PS.2, SSDF-3-RV.3 |
| GitHub Actions | [GitHub Actions](https://docs.github.com/en/actions/) | SSDF-1-PS.3 |
| GitHub Actions (.github/workflows) | [GitHub Actions (.github/workflows)](https://docs.github.com/en/actions/about-github-actions/understanding-github-actions) | SSDF-1-PO.3 |
| GitHub Code Review | [GitHub Code Review](https://github.com/features/code-review) | SSDF-1-PS.1 |
| GitHub CODEOWNERS | [GitHub CODEOWNERS](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners/) | SSDF-1-PO.2 |
| Github CODEOWNERS | [Github CODEOWNERS](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners/) | SSDF-1-PS.1 |
| GitHub CodeQL | [GitHub CodeQL](https://codeql.github.com/), [GitHub CodeQL](https://codeql.github.com) | SSDF-1-PW.4, SSDF-1-PW.7, SSDF-1-PW.8, SSDF-2-PW.4, SSDF-2-PW.7, SSDF-3-PW.2, SSDF-3-PW.7 |
| GitHub Issue Templates | [GitHub Issue Templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository) | SSDF-1-PO.4 |
| GitHub Issues | [GitHub Issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/) | SSDF-1-PO.3 |
| GitHub Private Vulnerability Reporting | [GitHub Private Vulnerability Reporting](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/configuring-private-vulnerability-reporting-for-a-repository), [GitHub Private Vulnerability Reporting](https://docs.github.com/en/code-security/security-advisories) | CRA-1-17, CRA-3-23 |
| GitHub Repository Roles | [GitHub Repository Roles](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization) | SSDF-1-PO.4 |
| GitHub Repository Roles for an Organization | [GitHub Repository Roles for an Organization](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization/) | SSDF-1-PS.3 |
| GitHub Security Advisories | [GitHub Security Advisories](https://docs.github.com/en/code-security/security-advisories) | CRA-1-16, CRA-1-19, CRA-3-14, CRA-3-19, CRA-3-22, CRA-3-24, CRA-3-29, CRA-3-30 |
| GitHub Security Policy | [GitHub Security Policy](https://docs.github.com/en/code-security/) | SSDF-2-RV.1 |
| GitHub Signing Commits | [GitHub Signing Commits](https://docs.github.com/en/authentication/managing-commit-signature-verification/signing-commits) | SSDF-1-PS.1 |
| GitHub/GitLab Issues + Automation Bots | [GitHub/GitLab Issues + Automation Bots](https://www.github.com) | SSDF-3-RV.2 |
| GitLab | [GitLab](https://gitlab.com/), [GitLab](https://gitlab.com) | SSDF-1-PS.1, SSDF-2-PW.7 |
| GitLab (Community Edition) | [GitLab (Community Edition)](https://about.gitlab.com/) | SSDF-1-PW.4, SSDF-2-PW.4 |
| GitLab CI/CD | [GitLab CI/CD](https://docs.gitlab.com/ci/) | SSDF-1-PS.3 |
| GitLab CI/CD (.gitlab-ci.yml) | [GitLab CI/CD (.gitlab-ci.yml)](https://docs.gitlab.com/ci/pipelines/) | SSDF-1-PO.3 |
| Gitlab Code Review Guidelines | [Gitlab Code Review Guidelines](https://docs.gitlab.com/development/code_review/) | SSDF-1-PS.1 |
| GitLab CODEOWNERS | [GitLab CODEOWNERS](https://docs.gitlab.com/user/project/codeowners/) | SSDF-1-PO.2 |
| Gitlab CODEOWNERS | [Gitlab CODEOWNERS](https://docs.gitlab.com/user/project/codeowners/) | SSDF-1-PS.1 |
| GitLab Description Templates | [GitLab Description Templates](https://docs.gitlab.com/user/project/description_templates/) | SSDF-1-PO.4 |
| GitLab Roles and Permissions | [GitLab Roles and Permissions](https://docs.gitlab.com/user/permissions/) | SSDF-1-PS.3 |
| GitLab Signing | [GitLab Signing](https://docs.gitlab.com/ee/user/project/repository/signed_commits/) | SSDF-1-PW.4, SSDF-2-PW.4 |
| GitLab work tracking | [GitLab work tracking](https://docs.gitlab.com/topics/plan_and_track/) | SSDF-1-PO.3 |
| GitLeaks | [GitLeaks](https://gitleaks.io) | SSDF-2-PW.7 |
| Gitleaks | [Gitleaks](https://gitleaks.io/), [Gitleaks](https://gitleaks.io), [Gitleaks](https://github.com/gitleaks/gitleaks) | SSDF-1-PW.4, SSDF-1-PW.8, SSDF-1-RV.1, SSDF-2-PO.3, SSDF-2-PW.4, SSDF-2-PW.6, CRA-1-07, AI-1-29, AI-1-38, AI-2-29 |
| gittuf | [gittuf](https://gittuf.dev/) | SSDF-1-PS.1 |
| GNU Coreutils / sha256sum | [GNU Coreutils / sha256sum](https://www.gnu.org/software/coreutils/) | SSDF-2-PS.2 |
| GNU Guix | [GNU Guix](https://guix.gnu.org) | SSDF-2-PW.1 |
| Gnu Privacy Guard | [Gnu Privacy Guard](https://www.gnupg.org/) | SSDF-3-PS.2, SSDF-3-PS.3 |
| Gnu Privacy GuardG | [Gnu Privacy GuardG](https://www.gnupg.org/) | SSDF-3-PS.1 |
| GnuPG | [GnuPG](https://gnupg.org/) | SSDF-2-PW.1 |
| GnuPG (GPG) | [GnuPG (GPG)](https://gnupg.org) | SSDF-1-PW.6 |
| Go reproducible builds | [Go reproducible builds](https://go.dev/blog/rebuild) | SSDF-1-PO.3 |
| Gosec | [Gosec](https://github.com/golangci/golangci-lint/) | SSDF-2-PW.6 |
| Gradle | [Gradle](https://docs.gradle.org/current/userguide/working_with_files.html#sec:reproducible_archives) | SSDF-1-PO.3 |
| Grafana | [Grafana](https://github.com/grafana/grafana) | AI-3-24 |
| Grafeas | [Grafeas](https://grafeas.io/), [Grafeas](https://github.com/grafeas/grafeas) | SSDF-2-PS.1, SSDF-2-PS.2, SSDF-2-RV.3 |
| Great Expectations | [Great Expectations](https://github.com/great-expectations/great_expectations) | AI-1-19 |
| Grype | [Grype](https://github.com/anchore/grype/), [Grype](https://github.com/anchore/grype) | SSDF-1-PS.3, SSDF-1-PW.2, SSDF-1-PW.4, SSDF-1-PW.6, SSDF-1-PW.8, SSDF-1-RV.1, SSDF-1-RV.3, SSDF-2-PO.1, SSDF-2-PO.4, SSDF-2-PW.1, SSDF-2-PW.2, SSDF-2-PW.4, SSDF-2-PW.6, SSDF-2-PW.8, SSDF-2-RV.1, SSDF-3-PO.3, SSDF-3-PO.4, SSDF-3-PW.1, SSDF-3-PW.4, SSDF-3-PW.5, SSDF-3-PW.8, SSDF-3-RV.1, SSDF-3-RV.2, SSDF-3-RV.3, CRA-2-07, CRA-2-14, CRA-3-08, CRA-3-15, CRA-3-21, AI-3-42 |
| GUAC | [GUAC](https://github.com/guacsec/guac), [GUAC](https://guac.sh/) | SSDF-1-RV.2, SSDF-2-RV.2, AI-2-12, AI-2-17, AI-3-12, AI-3-30, AI-3-41, AI-3-44 |
| gVisor | [gVisor](https://gvisor.dev/) | AI-1-05, AI-2-38 |
| Harbor | [Harbor](https://goharbor.io/), [Harbor](https://goharbor.io), [Harbor](https://github.com/goharbor/harbor) | SSDF-1-PW.4, SSDF-2-PS.1, SSDF-2-PS.2, SSDF-2-PS.3, SSDF-2-PW.4, SSDF-2-PW.5, SSDF-3-PO.5, SSDF-3-PS.1, SSDF-3-PS.2, SSDF-3-PS.3, CRA-2-01, CRA-2-03, CRA-2-04, CRA-2-22, CRA-3-18, CRA-3-20 |
| Hermetic builds with Konflux-ci | [Hermetic builds with Konflux-ci](https://konflux-ci.dev/docs/building/hermetic-builds/) | SSDF-2-PO.3 |
| Hermeto | [Hermeto](https://hermetoproject.github.io/hermeto/) | SSDF-2-PO.3, SSDF-2-PW.1, SSDF-2-PW.6 |
| Hoppr | [Hoppr](https://hoppr.dev/) | SSDF-1-PS.3, SSDF-1-RV.1, SSDF-2-PW.6, SSDF-3-PS.2, SSDF-3-PS.3, SSDF-3-PW.1, SSDF-3-RV.1 |
| Husky | [Husky](https://typicode.github.io/husky/) | SSDF-1-RV.3 |
| In-Toto | [In-Toto](https://in-toto.io), [In-Toto](https://in-toto.io/) | SSDF-2-PW.1, SSDF-2-PW.5, SSDF-2-PW.9, SSDF-3-PO.3, SSDF-3-PO.4, SSDF-3-PO.5, SSDF-3-PS.1, SSDF-3-PS.2, SSDF-3-PS.3, SSDF-3-PW.2 |
| In-toto | [In-toto](https://in-toto.io/), [In-toto](https://in-toto.io//), [In-toto](https://in-toto.io) | SSDF-2-PO.5, SSDF-2-PS.1, SSDF-2-PS.2, SSDF-2-PW.8 |
| in-toto | [in-toto](https://in-toto.io/docs/what-is-in-toto/), [in-toto](https://in-toto.io/) | SSDF-1-PO.3, CRA-2-05, CRA-2-22, AI-1-24, AI-2-01, AI-2-07, AI-2-14, AI-2-33 |
| In-toto framework | [In-toto framework](https://in-toto.io/docs/what-is-in-toto/) | SSDF-2-PO.3, SSDF-3-PO.3 |
| in-toto framework | [in-toto framework](https://in-toto.io/docs/what-is-in-toto/) | SSDF-1-PO.3 |
| InSpec | [InSpec](https://www.chef.io/products/chef-inspec) | SSDF-2-PO.1, SSDF-2-PO.4, SSDF-2-PO.5 |
| Inspec | [Inspec](https://www.inspec.io), [Inspec](https://community.chef.io/tools/chef-inspec) | SSDF-3-PO.3, SSDF-3-PO.4, SSDF-3-PO.5, SSDF-3-PW.1, SSDF-3-PW.5, SSDF-3-PW.8, SSDF-3-PW.9 |
| InspecLog | [InspecLog](https://www.inspec.io) | SSDF-3-PO.1 |
| Inspect AI | [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) | AI-2-15, AI-2-21, AI-2-24, AI-3-52 |
| IntelliJ IDEA (Community Edition) | [IntelliJ IDEA (Community Edition)](https://www.jetbrains.com/idea/) | SSDF-1-PW.4 |
| Jaeger | [Jaeger](https://www.jaegertracing.io/) | AI-3-01 |
| Jenkins | [Jenkins](https://www.jenkins.io/), [Jenkins](https://www.jenkins.io) | SSDF-1-PS.3, SSDF-3-PO.5, SSDF-3-RV.2, AI-2-25, AI-2-31, AI-2-34, AI-3-17, AI-3-33, AI-3-34 |
| Jenkins Configuration as Code + Role Strategy Plugin | [Jenkins Configuration as Code + Role Strategy Plugin](https://plugins.jenkins.io/configuration-as-code/) | SSDF-2-PO.5 |
| Jenkins Jenkinsfile | [Jenkins Jenkinsfile](https://www.jenkins.io/solutions/pipeline/) | SSDF-1-PO.3 |
| Jenkins with Role Strategy Plugin | [Jenkins with Role Strategy Plugin](https://plugins.jenkins.io/role-strategy/) | SSDF-2-PO.2 |
| JFrog Artifactory OSS | [JFrog Artifactory OSS](https://jfrog.com/community/download-artifactory-oss/), [JFrog Artifactory OSS](https://jfrog.com/open-source/), [JFrog Artifactory OSS](https://github.com/jfrog/charts/blob/master/stable/artifactory-oss/README.md) | SSDF-1-PW.4, SSDF-2-PS.3, SSDF-2-PW.4, SSDF-3-PS.1, SSDF-3-PS.2 |
| Joern | [Joern](https://github.com/joernio/joern) | SSDF-2-RV.3 |
| JSON Schema | [JSON Schema](https://json-schema.org/) | AI-1-41 |
| JUnit | [JUnit](https://junit.org/) | SSDF-1-PW.4 |
| k6 | [k6](https://github.com/grafana/k6) | AI-2-23 |
| Keel | [Keel](https://keel.sh/) | SSDF-3-PW.4, SSDF-3-PW.6 |
| Keycloak | [Keycloak](https://www.keycloak.org/), [Keycloak](https://github.com/keycloak/keycloak) | SSDF-2-PO.2, SSDF-3-PS.1, AI-1-01, AI-1-40, AI-2-35, AI-3-02, AI-3-08, AI-3-15 |
| Keylime | [Keylime](https://keylime.dev/) | SSDF-2-PW.1 |
| KICS | [KICS](https://kics.io) | SSDF-2-PW.9 |
| kics | [kics](https://kics.io/) | SSDF-1-RV.3 |
| KICS (Checkmarx) | [KICS (Checkmarx)](https://kics.io) | SSDF-1-PW.9 |
| KICS (Keeping Infrastructure as Code Secure) | [KICS (Keeping Infrastructure as Code Secure)](https://kics.io) | SSDF-2-PW.2, SSDF-2-PW.4 |
| Konflux-ci | [Konflux-ci](https://konflux-ci.dev/docs/building/hermetic-builds/) | SSDF-1-PO.3 |
| Konflux-ci software factory for Tekton | [Konflux-ci software factory for Tekton](https://konflux-ci.dev/) | SSDF-1-PO.3, SSDF-2-PO.3, SSDF-3-PO.3 |
| Kube-bench | [Kube-bench](https://github.com/aquasecurity/kube-bench) | SSDF-3-PO.5, SSDF-3-PW.5 |
| Kube-hunter | [Kube-hunter](https://github.com/aquasecurity/kube-hunter/) | SSDF-3-PW.5 |
| kube-score | [kube-score](https://kube-score.com) | SSDF-2-PW.2, SSDF-2-PW.4 |
| Kubebench | [Kubebench](https://github.com/aquasecurity/kube-bench) | SSDF-3-RV.2 |
| Kubernetes | [Kubernetes](https://kubernetes.io/) | AI-2-38, AI-3-08, AI-3-14 |
| Kubernetes NetworkPolicy | [Kubernetes NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/) | AI-2-41 |
| Kubernetes RBAC | [Kubernetes RBAC](https://kubernetes.io/docs/reference/access-authn-authz/rbac/) | SSDF-2-PO.2 |
| Kubernetes RBAC + OPA Gatekeeper | [Kubernetes RBAC + OPA Gatekeeper](https://open-policy-agent.github.io/gatekeeper/website/docs/install/) | SSDF-3-PS.1 |
| Kubernetes RBAC / Keycloak | [Kubernetes RBAC / Keycloak](https://www.keycloak.org/getting-started/getting-started-kube/) | SSDF-3-PS.2 |
| Kubernetes RBAC / OPA Gatekeepr | [Kubernetes RBAC / OPA Gatekeepr](https://kubernetes.io/blog/2019/08/06/opa-gatekeeper-policy-and-governance-for-kubernetes/) | SSDF-3-PO.2 |
| Kured | [Kured](https://kured.dev/) | SSDF-3-PW.4, SSDF-3-PW.6 |
| Kyverno | [Kyverno](https://kyverno.io/), [Kyverno](https://kyverno.io) | SSDF-2-PO.1, SSDF-2-PO.5, SSDF-2-PS.1, SSDF-2-PS.2, SSDF-2-PS.3, SSDF-2-PW.1, SSDF-2-PW.2, SSDF-2-PW.4, SSDF-2-PW.9, SSDF-3-PO.5, SSDF-3-PW.4, SSDF-3-PW.5, CRA-2-06, CRA-2-09, AI-2-08, AI-2-39, AI-2-40, AI-3-27 |
| Let's Encrypt | [Let's Encrypt](https://letsencrypt.org/) | SSDF-1-PS.2 |
| LGTM | [LGTM](https://bounty.github.com/targets/lgtm.html) | SSDF-1-PW.2 |
| Locust | [Locust](https://github.com/locustio/locust) | AI-2-23 |
| Mantis Bug Tracker | [Mantis Bug Tracker](https://mantisbt.org/) | SSDF-1-PO.3 |
| Maven | [Maven](https://maven.apache.org/guides/mini/guide-reproducible-builds.html) | SSDF-1-PO.3 |
| Meson | [Meson](https://mesonbuild.com/), [Meson](https://mesonbuild.com) | SSDF-1-PW.6, SSDF-2-PW.6 |
| Microsoft Presidio | [Microsoft Presidio](https://github.com/microsoft/presidio) | AI-1-11, AI-2-19, AI-3-22, AI-3-48 |
| MLflow | [MLflow](https://github.com/mlflow/mlflow) | AI-2-10 |
| ModelScan | [ModelScan](https://github.com/protectai/modelscan) | AI-1-20, AI-2-03 |
| Nexus Repository OSS | [Nexus Repository OSS](https://www.sonatype.com/products/sonatype-nexus-repository), [Nexus Repository OSS](https://www.sonatype.com/products/nexus-repository), [Nexus Repository OSS](https://github.com/sonatype/nexus-public) | SSDF-2-PS.3, SSDF-2-PW.5, SSDF-3-PO.5 |
| Nikto | [Nikto](https://github.com/sullo/nikto/) | SSDF-3-PW.2, SSDF-3-PW.4 |
| Nix | [Nix](https://nixos.org/), [Nix](https://nixos.org) | SSDF-2-PS.1, SSDF-2-PW.1 |
| Notary | [Notary](https://notaryproject.dev) | SSDF-2-PW.1 |
| Notary (v2) | [Notary (v2)](https://notaryproject.dev) | SSDF-2-PW.5 |
| Notation | [Notation](https://github.com/notaryproject/notation) | SSDF-2-PS.2 |
| Notation (CNCF Notary v2) | [Notation (CNCF Notary v2)](https://github.com/notaryproject/notation) | SSDF-2-PS.1 |
| npm ci | [npm ci](https://docs.npmjs.com/cli/v9/commands/npm-ci) | SSDF-1-PO.3 |
| NuGet lock files | [NuGet lock files](https://learn.microsoft.com/en-us/nuget/consume-packages/package-references-in-project-files#locking-dependencies) | SSDF-1-PO.3 |
| NUnit | [NUnit](https://nunit.org/) | SSDF-1-PW.4 |
| OPA | [OPA](https://www.openpolicyagent.org/) | SSDF-2-PW.1, SSDF-2-PW.2, SSDF-2-PW.4 |
| OPA (Open Policy Agent) | [OPA (Open Policy Agent)](https://www.openpolicyagent.org) | SSDF-3-RV.2 |
| OPA Conftest | [OPA Conftest](https://www.openpolicyagent.org/) | SSDF-2-PW.9 |
| OPA Gatekeeper | [OPA Gatekeeper](https://github.com/open-policy-agent/gatekeeper), [OPA Gatekeeper](https://open-policy-agent.github.io/gatekeeper/) | SSDF-2-PS.1, SSDF-2-PS.2, SSDF-2-PS.3, CRA-2-06 |
| Open Policy Agent | [Open Policy Agent](https://www.openpolicyagent.org/) | SSDF-2-PO.1, SSDF-3-PO.1, SSDF-3-PO.3, SSDF-3-PW.5, CRA-1-04, CRA-1-06, CRA-1-08, CRA-1-10, CRA-2-09, CRA-2-11, CRA-2-19, AI-1-02, AI-1-04, AI-1-06, AI-1-10, AI-1-15, AI-1-30, AI-1-33, AI-1-36, AI-1-39, AI-2-08, AI-2-26, AI-2-32, AI-2-36, AI-2-39, AI-2-42, AI-3-02, AI-3-06, AI-3-15, AI-3-19, AI-3-27, AI-3-34, AI-3-36, AI-3-50 |
| Open Policy Agent (OPA) | [Open Policy Agent (OPA)](https://openpolicyagent.org/), [Open Policy Agent (OPA)](https://www.openpolicyagent.org), [Open Policy Agent (OPA)](https://www.openpolicyagent.org/) | SSDF-1-PW.4, SSDF-1-PW.9, SSDF-2-PO.3, SSDF-2-PO.4, SSDF-2-PW.4 |
| Open Policy Agent - GateKeeper | [Open Policy Agent - GateKeeper](https://github.com/open-policy-agent/gatekeeper) | SSDF-3-PO.5 |
| Open-Needs | [Open-Needs](https://open-needs.org/) | SSDF-1-PW.1, SSDF-2-PW.1 |
| OpenHands | [OpenHands](https://github.com/All-Hands-AI/OpenHands) | AI-3-31 |
| OpenPGP | [OpenPGP](https://www.openpgp.org/) | SSDF-1-PS.2 |
| OpenRMF | [OpenRMF](https://www.openrmf.io/) | SSDF-1-PW.2, SSDF-2-PW.2 |
| OpenRMF® OSS | [OpenRMF® OSS](https://www.openrmf.io/) | SSDF-1-PW.1, SSDF-2-PW.1 |
| OpenSAMM (OWASP Software Assurance Maturity Model) | [OpenSAMM (OWASP Software Assurance Maturity Model)](https://owaspsamm.org) | SSDF-2-RV.3 |
| OpenSCAP | [OpenSCAP](https://www.open-scap.org), [OpenSCAP](https://www.open-scap.org/features/standards/), [OpenSCAP](https://www.open-scap.org/) | SSDF-2-PW.4, SSDF-2-PW.8, SSDF-2-PW.9, SSDF-3-PO.4, SSDF-3-PO.5, SSDF-3-PW.1, SSDF-3-PW.2, SSDF-3-PW.5, SSDF-3-PW.8, SSDF-3-PW.9, SSDF-3-RV.1, SSDF-3-RV.3 |
| OpenSearch | [OpenSearch](https://opensearch.org/) | AI-3-07, AI-3-09, AI-3-11, AI-3-13, AI-3-26, AI-3-28 |
| OpenSSF Model Signing | [OpenSSF Model Signing](https://github.com/sigstore/model-transparency), [OpenSSF Model Signing](https://openssf.org/projects/model-signing/) | AI-1-18, AI-2-01, AI-2-02, AI-2-13 |
| OpenSSF Scorecard | [OpenSSF Scorecard](https://github.com/ossf/scorecard), [OpenSSF Scorecard](https://securityscorecards.dev/) | SSDF-1-RV.3, CRA-1-11, CRA-1-12, CRA-3-11 |
| OpenSSF Scorecards | [OpenSSF Scorecards](https://github.com/ossf/scorecard) | SSDF-2-RV.3 |
| OpenSSF Vulnerability Disclosure Guide | [OpenSSF Vulnerability Disclosure Guide](https://github.com/ossf/oss-vulnerability-guide) | SSDF-2-RV.1 |
| OpenSSL | [OpenSSL](https://www.openssl.org) | SSDF-2-PW.1 |
| OpenTelemetry | [OpenTelemetry](https://opentelemetry.io/) | AI-1-07, AI-3-01, AI-3-03, AI-3-09, AI-3-11, AI-3-20, AI-3-22, AI-3-28, AI-3-53 |
| OpenTofu | [OpenTofu](https://opentofu.org/) | SSDF-1-PO.3 |
| OpenVAS | [OpenVAS](https://www.openvas.org/) | SSDF-3-PW.6 |
| OpenVAS / Greenbone | [OpenVAS / Greenbone](https://www.openvas.org/) | SSDF-3-PW.4, SSDF-3-PW.8 |
| OpenVEX | [OpenVEX](https://github.com/openvex) | CRA-3-06 |
| OpenXPKI | [OpenXPKI](https://www.openxpki.org/) | SSDF-1-PS.2 |
| ORT | [ORT](https://github.com/oss-review-toolkit/ort) | AI-1-22, AI-1-32 |
| Ortelius | [Ortelius](https://ortelius.io/), [Ortelius](https://oretlius.io), [Ortelius](https://ortelius.io) | SSDF-1-PS.3, SSDF-2-RV.1, SSDF-2-RV.2, SSDF-3-PS.2, SSDF-3-PW.1, SSDF-3-PW.2, SSDF-3-PW.4, SSDF-3-PW.8, SSDF-3-PW.9, SSDF-3-RV.1, SSDF-3-RV.2, SSDF-3-RV.3, CRA-3-01, CRA-3-02, CRA-3-03, CRA-3-04, CRA-3-05, CRA-3-06, CRA-3-07, CRA-3-09, CRA-3-12, CRA-3-13, CRA-3-20, CRA-3-25, AI-2-17, AI-3-12, AI-3-30, AI-3-37, AI-3-41, AI-3-44, AI-3-46 |
| Ortelius Evidence Store | [Ortelius Evidence Store](https://ortelius.io), [Ortelius Evidence Store](https://Ortelius.io), [Ortelius Evidence Store](https://ortelius.io/) | SSDF-1-RV.1, SSDF-1-RV.2, SSDF-3-PO.1, SSDF-3-PO.2, SSDF-3-PO.3, SSDF-3-PO.4, SSDF-3-PS.1, SSDF-3-PS.3 |
| OSCAL (NIST) | [OSCAL (NIST)](https://github.com/usnistgov/OSCAL) | SSDF-2-RV.3 |
| OSQuery | [OSQuery](https://github.com/osquery/osquery), [OSQuery](https://osquery.io) | SSDF-3-PO.4, SSDF-3-PO.5, SSDF-3-RV.3 |
| osquery | [osquery](https://osquery.io/) | SSDF-3-PW.5 |
| OSS Review Toolkit | [OSS Review Toolkit](https://oss-review-toolkit.org/) | SSDF-2-PS.3 |
| OSS Review Toolkit (ORT) | [OSS Review Toolkit (ORT)](https://oss-review-toolkit.github.io/ort/), [OSS Review Toolkit (ORT)](https://oss-review-toolkit.org) | SSDF-1-PW.4, SSDF-1-PW.6, SSDF-2-PW.4 |
| OSV | [OSV](https://osv.dev/) | CRA-1-18, CRA-1-19, CRA-3-24, CRA-3-30, AI-2-17, AI-3-29, AI-3-40, AI-3-43 |
| OSV Vulnerability Database | [OSV Vulnerability Database](https://osv.dev) | SSDF-2-RV.1 |
| OSV-Scanner | [OSV-Scanner](https://github.com/google/osv-scanner) | SSDF-1-RV.1, SSDF-2-RV.1, CRA-1-11, CRA-1-14, CRA-1-15, CRA-2-07, CRA-2-14, CRA-3-09, CRA-3-11, AI-1-16, AI-1-21, AI-1-28, AI-2-04, AI-2-28, AI-3-40 |
| OSV.dev | [OSV.dev](https://osv.dev/) | CRA-3-01, CRA-3-08 |
| OWASP Amass | [OWASP Amass](https://owasp.org/www-project-amass/) | SSDF-1-PW.1, SSDF-2-PW.1 |
| OWASP ASVS | [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) | SSDF-1-PW.4, SSDF-2-PW.4 |
| OWASP DefectDojo | [OWASP DefectDojo](https://www.defectdojo.org/) | SSDF-1-RV.2 |
| OWASP Defectdojo | [OWASP Defectdojo](https://owasp.org/www-project-defectdojo/) | SSDF-1-PW.4, SSDF-2-PW.4 |
| OWASP Dependency Check | [OWASP Dependency Check](https://owasp.org/www-project-dependency-check/) | SSDF-1-RV.1 |
| OWASP Dependency Track | [OWASP Dependency Track](https://owasp.org/www-project-dependency-track/), [OWASP Dependency Track](https://dependencytrack.org) | SSDF-2-PW.6, SSDF-3-PO.3, SSDF-3-RV.1, SSDF-3-RV.2 |
| OWASP Dependency-Check | [OWASP Dependency-Check](https://owasp.org/www-project-dependency-check/) | SSDF-1-PS.3, SSDF-1-PW.2, SSDF-1-PW.4, SSDF-1-PW.5, SSDF-1-PW.7, SSDF-1-PW.8, SSDF-2-PO.4, SSDF-2-PW.4, SSDF-2-PW.5, SSDF-2-PW.7, CRA-1-14 |
| OWASP Dependency-Track | [OWASP Dependency-Track](https://dependencytrack.org), [OWASP Dependency-Track](https://github.com/DependencyTrack/dependency-track), [OWASP Dependency-Track](https://owasp.org/www-project-dependency-track/), [OWASP Dependency-Track](https://dependencytrack.org/) | SSDF-2-PW.1, SSDF-2-RV.2, SSDF-3-PS.1, SSDF-3-PS.2, SSDF-3-PW.1, SSDF-3-PW.4, CRA-2-13, CRA-2-14, CRA-2-16, CRA-2-21, CRA-3-01, CRA-3-02, CRA-3-04, CRA-3-07, CRA-3-08, CRA-3-11, CRA-3-21 |
| OWASP ModSecurity CRS | [OWASP ModSecurity CRS](https://coreruleset.org) | SSDF-2-RV.2 |
| OWASP pytm | [OWASP pytm](https://github.com/izar/pytm), [OWASP pytm](https://github.com/OWASP/pytm) | CRA-1-02, AI-1-08, AI-1-12, AI-1-15 |
| OWASP SAMM | [OWASP SAMM](https://owasp.org/www-project-samm/) | SSDF-1-PW.4, SSDF-2-PW.4 |
| OWASP Threat Dragon | [OWASP Threat Dragon](https://owasp.org/www-project-threat-dragon/) | SSDF-1-PW.1, SSDF-2-PW.1, CRA-1-01, CRA-1-02, CRA-1-03, CRA-1-05, CRA-1-09, AI-1-08, AI-1-09, AI-1-10, AI-1-11, AI-1-13, AI-1-14 |
| OWASP ZAP | [OWASP ZAP](https://www.zaproxy.org/), [OWASP ZAP](https://www.zaproxy.org) | SSDF-1-PW.4, SSDF-1-PW.5, SSDF-1-PW.7, SSDF-2-PW.4, SSDF-2-PW.5, SSDF-2-PW.7, SSDF-2-RV.1, CRA-2-08, CRA-2-09, CRA-2-10, CRA-2-20, CRA-3-10, AI-1-27, AI-2-20, AI-2-30, AI-3-49 |
| package-lock.json | [package-lock.json](https://docs.npmjs.com/cli/v7/configuring-npm/package-lock-json) | SSDF-1-PO.3 |
| PHP Composer | [PHP Composer](https://getcomposer.org/) | SSDF-1-PO.3 |
| pip freeze | [pip freeze](https://pip.pypa.io/en/stable/cli/pip_freeze/) | SSDF-1-PO.3 |
| Playwright | [Playwright](https://playwright.dev/) | SSDF-1-PW.4, SSDF-2-PW.4 |
| PMD | [PMD](https://pmd.github.io/), [PMD](https://pmd.github.io) | SSDF-1-PW.7, SSDF-1-PW.8, SSDF-2-PW.7 |
| Podman | [Podman](https://podman.io/) | AI-1-05 |
| pre-commit | [pre-commit](https://pre-commit.com/) | SSDF-1-RV.3 |
| Prometheus | [Prometheus](https://prometheus.io/) | AI-3-20, AI-3-24 |
| Prometheus + Alertmanager | [Prometheus + Alertmanager](https://prometheus.io/docs/alerting/latest/alertmanager/), [Prometheus + Alertmanager](https://github.com/prometheus/alertmanager) | SSDF-3-PO.2, SSDF-3-PO.5 |
| Prometheus and Loki | [Prometheus and Loki](https://grafana.com/docs/loki/latest/get-started/overview/) | SSDF-3-PO.4 |
| Promptfoo | [Promptfoo](https://github.com/promptfoo/promptfoo) | AI-1-09, AI-1-37, AI-2-15, AI-2-18, AI-2-19, AI-2-21, AI-2-22, AI-2-24, AI-3-04, AI-3-17, AI-3-21, AI-3-47, AI-3-48, AI-3-50, AI-3-51, AI-3-52 |
| Protobom | [Protobom](https://openssf.org/projects/protobom/) | SSDF-1-PS.3 |
| pylock.toml | [pylock.toml](https://packaging.python.org/en/latest/specifications/pylock-toml/#pylock-toml-spec) | SSDF-1-PO.3 |
| Pytest | [Pytest](https://docs.pytest.org/en/stable/index.html) | SSDF-1-PW.4, SSDF-2-PW.4 |
| pytest | [pytest](https://pytest.org/) | AI-1-27, AI-2-30 |
| Ratify | [Ratify](https://github.com/deislabs/ratify) | SSDF-2-PS.1, SSDF-2-PS.2, SSDF-2-PS.3 |
| rebuildered | [rebuildered](https://github.com/kpcyrd/rebuilderd) | SSDF-2-PS.3, SSDF-2-PW.4 |
| Redmine | [Redmine](https://www.redmine.org/) | SSDF-1-PO.3 |
| Rekor | [Rekor](https://github.com/sigstore/rekor/), [Rekor](https://github.com/sigstore/rekor) | SSDF-3-PS.3, SSDF-3-PW.5, SSDF-3-PW.6, SSDF-3-PW.7 |
| Rekor Sigstore | [Rekor Sigstore](https://docs.sigstore.dev/logging/overview/) | SSDF-3-PS.1 |
| Rekore | [Rekore](https://github.com/sigstore/rekor) | SSDF-3-PW.2, SSDF-3-PW.4 |
| Renovate | [Renovate](https://www.mend.io/renovate/), [Renovate](https://github.com/renovatebot/renovate) | SSDF-1-PS.3, SSDF-1-RV.2, SSDF-2-RV.2, CRA-1-10, CRA-1-15, CRA-3-13, CRA-3-14, CRA-3-15, CRA-3-16, AI-3-32 |
| Reproducible Builds | [Reproducible Builds](https://reproducible-builds.org) | SSDF-2-PW.6 |
| Reproducible Builds Framework | [Reproducible Builds Framework](https://reproducible-builds.org) | SSDF-2-PW.1 |
| Requiring code change approvals and protecting the main branch | [Requiring code change approvals and protecting the main branch](https://docs.github.com/en/organizations/managing-organization-settings/managing-pull-request-reviews-in-your-organization/) | SSDF-1-PO.5 |
| Requiring code change approvals by protecting the main branch | [Requiring code change approvals by protecting the main branch](https://docs.gitlab.com/user/project/repository/branches/protected/) | SSDF-1-PO.5 |
| Requiring multifactor authentication | [Requiring multifactor authentication](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-two-factor-authentication-for-your-organization/requiring-two-factor-authentication-in-your-organization), [Requiring multifactor authentication](https://docs.gitlab.com/security/two_factor_authentication/) | SSDF-1-PO.5 |
| Requiring signed commits | [Requiring signed commits](https://docs.github.com/en/organizations/managing-organization-settings/managing-the-commit-signoff-policy-for-your-organization/) | SSDF-1-PO.5 |
| Requiring signed commits via push rules | [Requiring signed commits via push rules](https://docs.gitlab.com/user/project/repository/push_rules/) | SSDF-1-PO.5 |
| Retire.js | [Retire.js](https://retirejs.github.io/), [Retire.js](https://retirejs.github.io/retire.js/) | SSDF-1-PW.7, SSDF-1-PW.8, SSDF-2-PW.7 |
| rmtoo | [rmtoo](https://rmtoo.florath.net/) | SSDF-1-PW.1, SSDF-2-PW.1 |
| Roles and Permissions | [Roles and Permissions](https://docs.gitlab.com/user/permissions/) | SSDF-1-PO.4 |
| Roles in an Organization | [Roles in an Organization](https://docs.github.com/en/organizations/managing-peoples-access-to-your-organization-with-roles/roles-in-an-organization/) | SSDF-1-PO.4 |
| Saltstack | [Saltstack](https://github.com/saltstack/salt) | SSDF-3-PW.9 |
| ScanCode Toolkit | [ScanCode Toolkit](https://scancode-toolkit.readthedocs.io/en/stable/), [ScanCode Toolkit](https://scancode-toolkit.readthedocs.io), [ScanCode Toolkit](https://github.com/aboutcode-org/scancode-toolkit) | SSDF-1-PW.4, SSDF-1-PW.6, SSDF-2-PW.4, AI-1-22, AI-1-32 |
| security.txt | [security.txt](https://securitytxt.org/) | CRA-3-23 |
| Selenium | [Selenium](https://www.selenium.dev/) | SSDF-1-PW.4, SSDF-2-PW.4 |
| Semgrep | [Semgrep](https://semgrep.dev/), [Semgrep](https://github.com/semgrep/semgrep), [Semgrep](https://semgrep.dev), [Semgrep](https://github.com/semgrep/semgrep/) | SSDF-1-PW.4, SSDF-1-PW.5, SSDF-1-PW.7, SSDF-1-PW.8, SSDF-1-RV.1, SSDF-1-RV.3, SSDF-2-PO.4, SSDF-2-PW.1, SSDF-2-PW.2, SSDF-2-PW.4, SSDF-2-PW.5, SSDF-2-PW.6, SSDF-2-PW.7, SSDF-2-RV.1, SSDF-3-PW.1, SSDF-3-PW.2, SSDF-3-PW.7, SSDF-3-RV.3, CRA-1-04, CRA-1-05, CRA-1-07, CRA-1-08, CRA-1-09, CRA-2-08, AI-1-12, AI-1-25, AI-1-26, AI-1-33, AI-2-20, AI-2-27, AI-3-33, AI-3-49 |
| Semgreps | [Semgreps](https://github.com/semgrep/semgrep) | SSDF-2-RV.3 |
| Sigstore | [Sigstore](https://www.sigstore.dev/), [Sigstore](https://sigstore.dev/) | SSDF-1-PS.1, SSDF-1-PS.3, SSDF-1-PW.4 |
| Sigstore / Cosign | [Sigstore / Cosign](https://sigstore.dev) | SSDF-2-RV.2 |
| Sigstore Cosign | [Sigstore Cosign](https://sigstore.dev), [Sigstore Cosign](https://sigstore.dev/), [Sigstore Cosign](https://docs.sigstore.dev/cosign/), [Sigstore Cosign](https://github.com/sigstore/cosign), [Sigstore Cosign](https://www.sigstore.dev) | SSDF-1-PW.6, SSDF-2-PO.1, SSDF-2-PO.3, SSDF-2-PO.4, SSDF-2-PO.5, SSDF-2-PS.1, SSDF-2-PS.2, SSDF-2-PS.3, SSDF-2-PW.7, SSDF-2-PW.9, SSDF-3-PW.2, CRA-2-01, CRA-2-02, CRA-2-03, CRA-2-06, CRA-2-23, CRA-3-17, CRA-3-18, AI-1-18, AI-1-35, AI-2-02, AI-2-13, AI-2-33, AI-2-40 |
| Sigstore cosign | [Sigstore cosign](https://github.com/sigstore/cosign) | SSDF-3-PO.3, SSDF-3-PS.2 |
| Sigstore Cosign Attestations | [Sigstore Cosign Attestations](https://www.sigstore.dev) | SSDF-2-PW.8 |
| Sigstore Fulcio + Rekor | [Sigstore Fulcio + Rekor](https://www.sigstore.dev/) | SSDF-2-PS.1, SSDF-2-PS.2 |
| Sigstore Policy Controller | [Sigstore Policy Controller](https://github.com/sigstore/policy-controller) | SSDF-2-PS.1, SSDF-2-PS.2 |
| Sigstore Rekor | [Sigstore Rekor](https://github.com/sigstore/rekor) | SSDF-3-PO.3, SSDF-3-PO.4, SSDF-3-PO.5, SSDF-3-PS.2 |
| Sigstore(Cosign,Fulcio, Rekor) | [Sigstore(Cosign,Fulcio, Rekor)](https://www.sigstore.dev) | SSDF-2-PW.1, SSDF-2-PW.5 |
| SLSA | [SLSA](https://slsa.dev/) | CRA-2-05, CRA-2-23, AI-2-07, AI-2-14 |
| SLSA + slsa-verifier | [SLSA + slsa-verifier](https://slsa.dev/) | SSDF-2-PO.5 |
| SLSA Framework | [SLSA Framework](https://slsa.dev/) | SSDF-1-PO.3 |
| SLSA Framework + slsa-verifier | [SLSA Framework + slsa-verifier](https://slsa.dev/) | SSDF-2-PO.3 |
| SLSA Provenance | [SLSA Provenance](https://slsa.dev/) | SSDF-2-PS.3 |
| SLSA provenance (generators + verifier) | [SLSA provenance (generators + verifier)](https://slsa.dev/) | SSDF-2-PS.1, SSDF-2-PS.2 |
| Software Identification (SWID) Tagging Tools and Utilities | [Software Identification (SWID) Tagging Tools and Utilities](https://github.com/usnistgov/swid-tools/) | SSDF-1-PS.3 |
| SonarQube | [SonarQube](https://www.sonarsource.com/open-source-editions/sonarqube-community-edition/) | SSDF-1-PW.5, SSDF-1-PW.7, SSDF-2-PW.5 |
| SonarQube CE | [SonarQube CE](https://www.sonarsource.com/products/sonarqube/downloads/) | SSDF-2-RV.3 |
| SonarQube Community | [SonarQube Community](https://www.sonarsource.com/), [SonarQube Community](https://www.sonarsource.com/open-source-editions/sonarqube-community-edition/) | SSDF-1-RV.1, SSDF-1-RV.3, SSDF-2-PW.6 |
| SonarQube Community Build | [SonarQube Community Build](https://www.sonarsource.com/open-source-editions/sonarqube-community-edition/) | AI-1-26 |
| SonarQube Community Edition | [SonarQube Community Edition](https://www.sonarqube.org), [SonarQube Community Edition](https://www.sonarsource.com/products/sonarqube/) | SSDF-2-PW.7, SSDF-2-RV.1 |
| Sonartype Nexus OSS | [Sonartype Nexus OSS](https://www.sonatype.com/products/nexus-community-edition-download) | SSDF-2-PW.4 |
| Sonatype Nexus OSS | [Sonatype Nexus OSS](https://www.sonatype.com/products/nexus-community-edition-download), [Sonatype Nexus OSS](https://github.com/sonatype/nexus-public) | SSDF-1-PW.4, SSDF-3-PS.1, SSDF-3-PS.2 |
| SOPS | [SOPS](https://github.com/getsops/sops) | AI-1-03, AI-2-37 |
| SourceForge | [SourceForge](https://sourceforge.net/) | SSDF-1-PS.1 |
| SPDX | [SPDX](https://spdx.dev/), [SPDX](https://github.com/opensbom-generator/spdx-sbom-generator) | SSDF-1-PS.3, SSDF-1-PW.4, SSDF-2-PW.4, CRA-2-12, CRA-2-16, CRA-2-18 |
| SPIFFE/SPIRE | [SPIFFE/SPIRE](https://spiffe.io/) | SSDF-2-PW.1 |
| Spinnaker Dinghy | [Spinnaker Dinghy](https://github.com/armory/dinghy/) | SSDF-1-PO.3 |
| SPIRE | [SPIRE](https://spiffe.io/) | AI-1-01, AI-2-35 |
| SpotBugs | [SpotBugs](https://spotbugs.readthedocs.io/), [SpotBugs](https://spotbugs.github.io/), [SpotBugs](https://spotbugs.github.io) | SSDF-1-PW.5, SSDF-1-PW.7, SSDF-1-PW.8, SSDF-1-RV.3, SSDF-2-PW.5, SSDF-2-PW.7 |
| Step-CA | [Step-CA](https://smallstep.com/product/team/devops/index.html/) | SSDF-1-PS.2 |
| Subversion | [Subversion](https://subversion.apache.org/) | SSDF-1-PS.1 |
| Syft | [Syft](https://github.com/anchore/syft/), [Syft](https://github.com/anchore/syft) | SSDF-1-PS.3, SSDF-1-PW.6, SSDF-1-PW.8, SSDF-1-RV.1, SSDF-1-RV.3, SSDF-2-PO.3, SSDF-2-PW.1, SSDF-2-PW.6, SSDF-2-PW.8, SSDF-3-PO.3, SSDF-3-PO.4, SSDF-3-PS.1, SSDF-3-PS.2, SSDF-3-PS.3, SSDF-3-PW.1, SSDF-3-PW.4, SSDF-3-PW.5, SSDF-3-PW.6, SSDF-3-RV.1, SSDF-3-RV.3, CRA-1-13, CRA-2-12, CRA-2-13, CRA-2-15, CRA-2-17, AI-1-23, AI-1-31, AI-2-05, AI-2-09, AI-3-39 |
| Tekton | [Tekton](https://tekton.dev/) | AI-2-25, AI-2-31 |
| Tekton Chains | [Tekton Chains](https://github.com/tektoncd/chains), [Tekton Chains](https://tekton.dev/docs/chains), [Tekton Chains](https://tekton.dev/docs/chains/) | SSDF-2-PS.1, SSDF-2-PW.5, CRA-2-05, CRA-2-17, CRA-2-20, CRA-2-23 |
| Tekton Pipelines | [Tekton Pipelines](https://tekton.dev/) | SSDF-2-PO.2, SSDF-2-PO.5 |
| Tekton Pipelines-as-Code | [Tekton Pipelines-as-Code](https://pipelinesascode.com/) | SSDF-1-PO.3 |
| Tern | [Tern](https://github.com/tern-tools/tern/), [Tern](https://github.com/tern-tools/tern) | SSDF-1-PS.3, SSDF-1-PW.4, SSDF-1-PW.6, SSDF-2-PW.4 |
| Terrascan | [Terrascan](https://terrasolid.com/products/terrascan/) | SSDF-1-PW.2, SSDF-2-PW.2 |
| TestifySec | [TestifySec](https://github.com/testifysec) | SSDF-2-PS.3 |
| TestNG | [TestNG](https://testng.org/) | SSDF-1-PW.4, SSDF-2-PW.4 |
| Tetragon | [Tetragon](https://tetragon.io/) | AI-3-05, AI-3-23 |
| tfsec | [tfsec](https://aquasecurity.github.io/tfsec/) | SSDF-1-RV.3 |
| The GNU Privacy Guard | [The GNU Privacy Guard](https://www.gnupg.org/) | SSDF-1-PS.2 |
| The Hive | [The Hive](https://github.com/TheHive-Project/TheHive) | SSDF-3-PO.3, SSDF-3-PW.4 |
| The Update Framework (TUF) | [The Update Framework (TUF)](https://theupdateframework.io), [The Update Framework (TUF)](https://theupdateframework.io/) | SSDF-2-PW.1, SSDF-2-PW.5, CRA-3-17, CRA-3-18 |
| TheHive | [TheHive](https://github.com/TheHive-Project/TheHive) | CRA-1-20, CRA-3-25, CRA-3-26, CRA-3-27, CRA-3-28 |
| Threagile | [Threagile](https://threagile.io/) | SSDF-1-PW.1, SSDF-2-PW.1 |
| ThreatSpec | [ThreatSpec](https://threatspec.org) | SSDF-2-PW.2 |
| TLSNotary Protocol | [TLSNotary Protocol](https://docs.tlsnotary.org/) | SSDF-1-PS.3 |
| Trac | [Trac](https://trac.edgewall.org/) | SSDF-1-PO.3 |
| Tripwire OSS | [Tripwire OSS](https://github.com/Tripwire/tripwire-open-source) | SSDF-3-PS.1, SSDF-3-PS.2, SSDF-3-PS.3, SSDF-3-PW.2 |
| Trivy | [Trivy](https://trivy.dev/), [Trivy](https://github.com/aquasecurity/trivy), [Trivy](https://aquasecurity.github.io/trivy/), [Trivy](https://aquasecurity.github.io/trivy), [Trivy](https://trivy.dev/latest/), [Trivy](https://github.com/anchore/grype) | SSDF-1-PS.3, SSDF-1-PW.2, SSDF-1-RV.1, SSDF-2-PO.1, SSDF-2-PO.3, SSDF-2-PO.4, SSDF-2-PO.5, SSDF-2-PW.1, SSDF-2-PW.4, SSDF-2-PW.6, SSDF-2-PW.8, SSDF-2-PW.9, SSDF-3-PO.3, SSDF-3-PO.4, SSDF-3-PS.3, SSDF-3-PW.1, SSDF-3-PW.4, SSDF-3-PW.5, SSDF-3-PW.6, SSDF-3-PW.8, SSDF-3-RV.1, SSDF-3-RV.2, SSDF-3-RV.3, CRA-2-07, CRA-2-08, CRA-2-10, CRA-2-20, CRA-3-10, CRA-3-15, CRA-3-21, AI-1-16, AI-1-21, AI-1-28, AI-2-04, AI-2-28, AI-3-29, AI-3-33, AI-3-37, AI-3-42, AI-3-46 |
| Trivy (Config Scanning) | [Trivy (Config Scanning)](https://aquasecurity.github.io/trivy) | SSDF-2-PW.2 |
| TruffleHog | [TruffleHog](https://trufflesecurity.com/), [TruffleHog](https://trufflesecurity.com) | SSDF-1-PW.4, SSDF-1-PW.8, SSDF-2-PW.4 |
| TUF | [TUF](https://theupdateframework.io/) | CRA-2-02, CRA-2-03 |
| Updatecli | [Updatecli](https://www.updatecli.io/) | SSDF-1-PS.3 |
| uv | [uv](https://docs.astral.sh/uv/pip/compile/) | SSDF-1-PO.3 |
| Vault by HashiCorp | [Vault by HashiCorp](https://www.vaultproject.io/) | SSDF-2-PO.2, SSDF-2-PO.3, SSDF-2-PO.5 |
| Velociraptor | [Velociraptor](https://docs.velociraptor.app/) | AI-3-13 |
| VEX | [VEX](https://cyclonedx.org/capabilities/vex/) | SSDF-1-RV.2 |
| VEX (Vulnerability Exploitability eXchange) + OpenVEX | [VEX (Vulnerability Exploitability eXchange) + OpenVEX](https://github.com/openvex) | SSDF-3-RV.1 |
| Visual Studio Code | [Visual Studio Code](https://code.visualstudio.com/) | SSDF-1-PW.4 |
| Vulners API | [Vulners API](https://vulners.com) | SSDF-2-RV.2 |
| Vulners CLI/API | [Vulners CLI/API](https://vulners.com) | SSDF-2-RV.1 |
| Vulnix | [Vulnix](https://github.com/nix-community/vulnix) | SSDF-3-PW.4 |
| Vulns | [Vulns](https://vuls.io/) | SSDF-1-RV.2 |
| Wapiti | [Wapiti](https://github.com/wapiti-scanner/wapiti) | SSDF-3-PW.1, SSDF-3-PW.2, SSDF-3-PW.8 |
| Wazuh | [Wazuh](https://github.com/wazuh/wazuh), [Wazuh](https://wazuh.com/) | SSDF-3-PS.1, SSDF-3-PS.2, SSDF-3-PW.1, SSDF-3-PW.9, CRA-3-10, CRA-3-26, AI-3-07, AI-3-10, AI-3-25, AI-3-26 |
| Wazuh SIEM | [Wazuh SIEM](https://github.com/wazuh/wazuh) | SSDF-3-PO.4, SSDF-3-PO.5 |
| Yamllint | [Yamllint](https://yamllint.readthedocs.io) | SSDF-1-PW.9 |
| yarn.lock | [yarn.lock](https://classic.yarnpkg.com/lang/en/docs/cli/install/) | SSDF-1-PO.3 |
| Yocto Project | [Yocto Project](https://www.yoctoproject.org) | SSDF-2-PW.6 |
| Zap (Zed Attack Proxy) | [Zap (Zed Attack Proxy)](https://www.zaproxy.org/) | SSDF-2-PW.1, SSDF-2-PW.8, SSDF-3-PW.1, SSDF-3-PW.2, SSDF-3-PW.8 |
<!-- END GENERATED: tools -->

## Observations for the guide maintainers

These points were checked against the guide at commit `70b21a0b43ea87f5def6d4bb52065bb19ec99eee`. They are for the maintainers to confirm; this page does not change the guide.

- PW.4.3 says "Moved to PW.4.4" in Phase 1, but "Moved to PW.1.3" in Phases 2 and 3.
- Phase 1 has no PO.1 table. Phases 2 and 3 do, with tasks PO.1.1 and PO.1.2.
- Phase 1 RV.1 writes task RV.1.2 as plain text ("RV.1.2: Review, analyze, and/or test") with no label, unlike RV.1.1 and RV.1.3. It is counted here as a task. Phase 1 PW.5 also repeats PW.5.1 inside its own task text, without a label; that repeat is not counted twice.
- No phase has a PO.1.3 task, but PO.4.3 is listed in Phase 1. This is worth checking against NIST SP 800-218 v1.1, which was not consulted for this page.
- The Phase 1 PW.4 practice has no marked-up title. Its description begins with the title that Phases 2 and 3 mark up for PW.4, with no space before the description text, so the Phase 1 row uses that title. The guide still lacks that title markup in Phase 1.
- Tool names are spelled more than one way. Examples: "Argo CD" and "ArgoCD"; "Dependency Track" and "Dependency-Track"; "GitHub CODEOWNERS" and "Github CODEOWNERS"; "In-Toto", "In-toto" and "in-toto"; "KICS" and "kics". The Tools index lists each spelling separately.
- The CRA Phase 2 SBOM page spells "Genearation" in both its title and its link title.
- The CRA Phase 1 Vulnerability Disclosure Preparation page spells "Disclousres Preperation" in its title, its link title and its description. The Source column of its rows shows the link title.

## Updating this page

Regenerate the page after the guide commit changes. Clone the guide outside this repository, check out the commit, and run the generator from the repository root:

```sh
git clone https://github.com/cdfoundation/CICD-Cybersecurity.git <guide-checkout>
git -C <guide-checkout> checkout <commit>
python3 scripts/guide_inventory.py --guide <guide-checkout>
```

The default mode rewrites the generated blocks and the `guide_commit` and `guide_commit_date` front matter, and it updates `scripts/guide_inventory_ids.json`. If the ledger is missing while the page already has CRA or AI row IDs, the default mode stops rather than renumber the rows; restore the ledger from git. Pass `--init-ledger` only to start a new ledger on purpose; that renumbers rows. To confirm the page matches a checkout without writing anything, run:

```sh
python3 scripts/guide_inventory.py --check --guide <guide-checkout>
```

The Observations section is written by hand, so the generator does not change it. After the pinned commit changes, re-check each point in Observations for the guide maintainers against the new commit, and update the commit named in that section's first sentence.

Run the unit tests with:

```sh
python3 -m unittest discover -s scripts -p 'test_*.py'
```

To check every source link and heading anchor against the live site, run this by hand; it needs network access and is not part of CI:

```sh
python3 scripts/guide_inventory.py --check-links
```

CI runs the unit tests and `--check` against the commit in `guide_commit`. `--check` also requires the ID ledger to be present and up to date. Commit the ledger together with the page; `--check` never writes it.
