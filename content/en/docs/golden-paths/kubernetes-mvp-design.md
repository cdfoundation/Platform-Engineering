---
title: "Design: Executable Golden Path MVP for Kubernetes"
description: "Design for a runnable, local golden path from merge to a Kubernetes workload, using the tools of the open source SSDF reference architecture."
---

# Design: Executable Golden Path MVP for Kubernetes

This is the design for a small, runnable golden path: a developer merges a change, and the
platform builds it, checks it, releases it and deploys it to a local Kubernetes cluster. It
is the design step of
[issue #8](https://github.com/cdfoundation/Platform-Engineering/issues/8), written for
review before any code exists.

The example makes one slice of the
[open source SSDF reference architecture](../reference-architectures/open-source-ssdf-cicd.md)
executable. It uses the same core tools, with Flux CD, an alternative that page lists, in
place of Argo CD. Every step is defined by what it reads and writes, so each tool can be
replaced on its own.

## Developer workflow

The pull request and the merge run the same build. Only a merge publishes anything.

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Developer
    participant Git as GitHub fork
    participant Relay as Webhook relay
    participant Build as Build pipeline
    participant Chains as Tekton Chains
    participant Reg as Harbor

    Dev->>Dev: Clone, build and test locally
    Dev->>Git: Open or merge a pull request
    Git->>Relay: Webhook event
    Relay->>Build: Forward the event
    Build->>Build: Check the webhook secret,<br/>then build, test and scan
    Build-->>Git: Report results
    alt Pull request
        Note over Build: Stop, nothing published
    else Merge
        Build->>Reg: Push image and SBOM by digest
        Chains->>Build: Read the finished run's results
        Chains->>Reg: Attach signature and signed provenance
        Note over Chains: Mark the run signed,<br/>which starts the release
    end
```

The release starts when Chains marks the merge's build run as signed.

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Developer
    participant Git as GitHub fork
    participant Chains as Tekton Chains
    participant Rel as Release pipeline
    participant Reg as Harbor
    participant Flux as Flux
    participant K8s as Cluster
    participant Kyv as Kyverno

    Chains->>Rel: Mark the build run signed,<br/>and the platform's trigger starts the release
    Rel->>Reg: Fetch signature, provenance and SBOM
    Rel->>Rel: Check the evidence with Conforma,<br/>stop if it fails
    Rel->>Git: Commit the digest to the release branch
    Flux->>Git: Poll the release branch
    Git-->>Flux: New commit
    Flux->>K8s: Apply the manifests
    K8s->>Kyv: Ask to admit the workload
    Kyv->>Reg: Fetch the signature for the digest
    Kyv-->>K8s: Admit if the signature is valid
    K8s->>Reg: Pull the image by digest
    loop Until healthy or timed out
        Rel->>K8s: Query rollout, running digest and health
        K8s-->>Rel: Current status
    end
    Dev->>K8s: Check status with the flux CLI
```

| Stage | What happens | Stops when |
| --- | --- | --- |
| Local | The developer clones the repository and builds and tests the application with its own commands. | — |
| Pull request | CI builds and tests the change, builds the image, scans it for vulnerabilities and secrets, and reports on the PR. Nothing is pushed or deployed. | A build, test or scan fails |
| Merge | CI builds and scans the image, pushes it by digest, and each scan result is recorded against that digest in signed build provenance. | A build, test or scan fails |
| Release | A platform pipeline checks the signed evidence for that exact digest and, if it passes, commits the digest to the branch the GitOps controller reads. | Evidence is missing, invalid, for another digest, or records a failed check |
| Deploy | The GitOps controller rolls the digest out. The cluster admits only images the pipeline signed. The release pipeline waits for the rollout, then [verifies the deployment](#verify-the-deployment). | Image unsigned or referenced by tag, rollout fails or times out, wrong digest running, or app unhealthy |

### Developer and platform responsibilities

| | Developer | Platform |
| --- | --- | --- |
| Application source, Dockerfile, Kustomize manifests | Owns | Checks them in CI |
| Pipeline definitions | Supplies parameters, such as build and test commands | Owns; the app repo references them by digest |
| Release policy and admission policy | Reads the result | Owns |
| Image digest in the release branch | Never edits it | The release pipeline is the only writer |
| Signing key, release credential | No access | Held in platform namespaces |
| Deployment status | Reads it with the `flux` CLI | The GitOps controller reports it |

### Verify the deployment

The last task of the release pipeline has read-only access to the application's namespace
and to Flux's status. It waits, with a timeout, and passes only when:

1. Flux reports that it applied the release commit.
2. The Deployment's rollout is complete.
3. Every running pod reports the released digest as its image ID.
4. The application's health endpoint answers.

It records the release commit, the digest and the outcome as results of the release run.
Those are lost when the cluster is deleted. The lasting record is the release commit, which
holds the digest and Conforma's report. A failed check fails the run; it doesn't roll back.

## Architecture

Everything runs in one kind cluster on the laptop except the developer's GitHub fork and a
webhook relay that forwards GitHub's events into the cluster.

From a pull request or merge to signed evidence in Harbor:

```mermaid
flowchart LR
    subgraph GIT["GitHub fork"]
        PR["Pull request"] -->|merge| MB["Default<br/>branch"]
    end
    PR -->|webhook| RL["Webhook<br/>relay"]
    MB -->|webhook| RL
    subgraph BT["Build pipeline (Tekton)"]
        PAC["Pipelines-<br/>as-Code"] --> A["Build and test<br/>BuildKit, Syft"] --> G["Scan<br/>Grype,<br/>TruffleHog"]
        G -->|PR| X["Stop; results<br/>on the PR"]
        G -->|merge| P["Push by<br/>digest"]
    end
    RL --> PAC
    P -->|run finished| C(["Tekton<br/>Chains"])
    P -.->|image, SBOM| H[("Harbor")]
    C -.->|signature,<br/>provenance| H
```

From signed evidence to a verified deployment:

```mermaid
flowchart LR
    C(["Tekton<br/>Chains"]) -->|run marked signed,<br/>trigger starts release| CF
    subgraph REL["Release pipeline (Tekton)"]
        CF["Conforma<br/>stops on failure"] -->|pass| GC["Release<br/>commit"] --> DV["Verify<br/>deployment"]
    end
    subgraph GIT["GitHub fork"]
        RB["Release<br/>branch"]
    end
    subgraph RUN["Deployment"]
        FL["Flux"] --> KV["Kyverno<br/>admission"] --> APP["Sample app"]
    end
    H[("Harbor")]
    GC -->|digest| RB
    RB -->|new commit| FL
    H -.->|signature,<br/>provenance, SBOM| CF
    H -.->|signature| KV
    H -.->|image pull| APP
    DV -.->|query rollout,<br/>digest, health| APP
```

In both diagrams, solid arrows show the path of a change from one step to the next, and dashed
arrows show data being stored or read.

The release pipeline writes its commit to the release branch on GitHub, and Flux polls that
branch with read-only access. Nothing else deploys to the application's namespace.

Flux installs the platform itself (Tekton, Harbor, Kyverno and the policies) from a separate
directory on the fork's default branch. Changes there take effect on merge and don't pass the
release gate. A real platform would keep them in its own repository, with its own reviewers.
The signing public key and the registry's CA certificate are not in Git, because each bootstrap
creates new ones. The bootstrap command writes them to the cluster, and Flux substitutes them
into the policies when it applies them.

Starting the release when Chains marks a build run signed is integration work: a small,
platform-owned trigger watches for the `chains.tekton.dev/signed` annotation on build
PipelineRuns and starts one release run for that digest. It ignores pull request runs, using the
event type that Pipelines-as-Code records on each run. Chains also marks the individual
TaskRuns, but the PipelineRun is marked only once the provenance for the whole run is signed.

### Registry access and trust

Pods and the node's container runtime use one name for Harbor, its Service DNS name, so the
image reference is the same everywhere:

- **Certificate:** the bootstrap command creates a local certificate authority and issues
  Harbor's certificate from it, valid for both the Service DNS name and the node-port address
  used below. Build pods, Chains, Conforma and Kyverno are given the CA certificate.
- **Node:** the container runtime doesn't use cluster DNS, so the bootstrap command writes a
  containerd registry configuration (`/etc/containerd/certs.d/<registry>/hosts.toml`) on the
  kind node. It sends that name to Harbor's node port and names the CA to trust.
- **Signature format:** Chains is set to `sigstore-bundle`, the format Cosign v3 uses, which
  attaches signatures and provenance to the image as OCI referrers. Harbor recognizes these
  signatures from version 2.15, so that is the minimum. Chains' default format stores them
  as tags instead and is the fallback if a tool can't read bundles.

## Credentials

The bootstrap command creates everything in this table except the two GitHub tokens, which
the developer creates and passes to it.

| Credential | Used by | Allows | Kept in | At teardown |
| --- | --- | --- | --- | --- |
| Signing key pair | Chains signs; Conforma and Kyverno verify with the public key | Signing images and provenance | Private key: the `signing-secrets` Secret in the `tekton-chains` namespace, never in Git | Destroyed with the cluster; see below |
| Release deploy key | Release pipeline | Pushing to the fork, limited by the branch rules below | Release namespace; public half on the fork | Delete it from the fork |
| Pipeline token (fine-grained, this fork only) | Pipelines-as-Code | Reading the code, and writing PR comments and commit statuses | Build namespace | Revoke it on GitHub |
| Renovate token (fine-grained, this fork only) | Renovate | Pushing update branches and opening PRs | Renovate's namespace | Revoke it on GitHub |
| Webhook secret | GitHub signs events; Pipelines-as-Code checks them | Starting a build run | Build namespace, and the webhook on the fork | Delete the webhook |
| Harbor push account | Merge runs, and Chains, which uses the registry credentials of the run it signs | Pushing to the sample app's project | Build namespace | Destroyed with the cluster |
| Harbor pull account | Conforma, Kyverno, and the node when it pulls the app's image | Reading the sample app's project | A copy in the release, Kyverno and application namespaces | Destroyed with the cluster |

- **Flux needs no credential.** A fork of a public repository is always public, so Flux reads
  both of its branches anonymously. A private copy would need a second, read-only deploy key.
- **Kyverno has its own copy of the pull account.** Its image policy names the Secret, which
  must be in Kyverno's namespace; it doesn't use the pod's `imagePullSecrets`.
- **The build and Chains share a push account.** The reference architecture separates them, but
  Chains uses the registry credentials of the run it signs. A build could therefore push a
  signature, but not a valid one, because it can't read the signing key.
- **Rotating the signing key:** create a new pair, set the release gate and the Kyverno policy
  to accept a signature from either key, then switch Chains to the new private key. Keep
  the old public key for as long as a digest it signed may still be deployed.
- **Revoking the signing key:** a plain key has no revocation service, so revoking it means
  removing its public key from the Conforma and Kyverno policies. Teardown does both halves:
  deleting the cluster destroys the private key and every policy that trusted it, and the next
  bootstrap creates a new pair.

### Branch rules on the fork

A deploy key with write access can push to any branch, so the setup adds rules to the fork:

- **Release branch, updates:** only the deploy key may push.
- **Release branch, history:** no force pushes and no deletion, with no exceptions, the deploy
  key included.
- **Default branch:** changes arrive only through a pull request, with no exceptions, so
  neither the deploy key nor Renovate can push to it directly.

This matches the Git host row of the reference architecture. GitHub grants the exception to
deploy keys as a group, not to one key, so the release key must be the only deploy key with
write access. The deploy key can still push to other branches, but nothing there reaches the
cluster without a merge.

## Component choices

The second column is the issue's starting list. The last column is the Cybersecurity SIG
task the tool is listed under, as in the reference architecture; a dash means none.

| Capability | In the issue | For the MVP | Why | Swap | SIG task |
| --- | --- | --- | --- | --- | --- |
| Sample application | Minimal containerized HTTP service | The same, in Go | Standard library only; one static binary on a minimal base image | Any service with a Dockerfile | — |
| Local Kubernetes | kind | kind | Recreated with one command; teardown is deleting the cluster | minikube, k3d | — |
| Git host | — | The developer's GitHub fork | Most developers already have one; no Git server to run | An in-cluster Git server, which needs no relay | — |
| Trigger | — | Pipelines-as-Code, through a webhook relay (gosmee) | Starts a run for the exact commit and reports on the PR; the relay is how its docs reach a local cluster | A self-hosted Actions runner, which needs no relay | [1.1 PO.3.1–PO.3.3](https://cybersecurity.cd.foundation/docs/ssdf/phase-1/ssdf-po/) |
| CI | GitHub Actions | Tekton | Chains can sign outside the build steps, and the release gate checks the provenance Chains writes; see [Why Tekton](#why-tekton-instead-of-github-actions) | GitHub Actions on a self-hosted runner in the cluster | — |
| Image build | BuildKit | BuildKit | Builds an ordinary Dockerfile unchanged | Buildah | [2.3 PW.6.1–PW.6.2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-pw/) |
| SBOM | — | Syft | One inventory of the image, for the scan and for later slices | Trivy | [2.3 PW.6.1–PW.6.2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-pw/) |
| Vulnerability scan | Trivy | Grype | Same role; the reference architecture's choice, with Trivy as its alternative | Trivy | [2.1 PO.4.1–PO.4.2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-po/) |
| Image secret scan | — | TruffleHog | A secret can arrive in a dependency or base layer without being in the repository | Trivy | [2.3 PW.4.1–PW.4.4](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-pw/) |
| Registry | OCI-compatible registry | Harbor, 2.15 or newer | Keeps the image, signature, provenance and SBOM together by digest; the reference architecture's choice | zot, which is lighter: a single binary with no separate database. It is a CNCF sandbox project, while Harbor is graduated | [2.2 PS.3.1–PS.3.2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-ps/) |
| Signing and provenance | Optionally Cosign | Tekton Chains | Signs outside the build steps, so a build can't sign its own result | Cosign from a platform-owned job | [2.2 PS.1.1](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-ps/) |
| Release gate | — | Conforma, with a small policy | One decision on signed evidence: valid signature and provenance, built by the platform's pipeline, both scans passed for this digest, SBOM present | Cosign policy mode; Conftest | [2.1 PO.1.1–PO.1.2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-po/) |
| Desired state in Git | The developer updates it | The release pipeline commits the approved digest to a release branch | The developer's part ends at the merge, and a digest can't reach the cluster without passing the gate | — | — |
| GitOps | Flux or Argo CD | Flux CD | Git is the only way to change what runs, and its default install is small, with no UI or sign-in component to secure | Argo CD, the reference architecture's choice | [2.1 PO.2.1–PO.2.3](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-po/) |
| Packaging | Kustomize | Kustomize | The release commit sets the image digest in the overlay | Helm | — |
| Admission | — | Kyverno | Runs only images the pipeline signed, referenced by digest and applied by the GitOps controller | Sigstore Policy Controller | [2.1 PO.5.1–PO.5.2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-po/), [2.2 PS.2.1](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-ps/), [2.2 PS.3.1–PS.3.2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-ps/) |
| Dependency updates | — | Renovate | The design pins versions and digests; Renovate keeps the pins current through PRs that pass the same checks | Dependabot | [2.4 RV.2.1–RV.2.2](https://cybersecurity.cd.foundation/docs/ssdf/phase-2/ssdf-rv/) |

### Why Tekton instead of GitHub Actions

The issue started from GitHub Actions. Reaching a registry inside kind isn't the deciding
reason: a self-hosted runner in the cluster would solve that and remove the public webhook
relay. The reasons are:

- **Signing is outside the build.** Chains watches finished runs and signs them with a key no
  pipeline step can read, so a build can't sign its own result.
- **The release gate depends on it.** Conforma checks the provenance Chains writes, including
  which pipeline ran and the result of each scan.
- **It follows the reference architecture,** which this example is meant to make runnable.

Moving to Actions on a self-hosted runner in the cluster would remove Pipelines-as-Code, the
relay and the webhook secret. In exchange:

- GitHub artifact attestations, or Cosign in a platform-owned job, would replace Chains.
- Artifact attestations are signed with the workflow's identity instead of a local key. For a
  public repository they are recorded in a public transparency log.
- Conforma's policy would check a workflow identity and a different provenance shape, and each
  scan result would need its own attestation.
- Kyverno's policy would trust that identity instead of the Chains public key.

### Dependency updates

Renovate runs on a schedule in the cluster, for this fork only. It opens PRs against the
default branch, never the release branch. PRs that change the app go through the same checks and
release gate as any other change. PRs that change the platform directory are only reviewed: they
take effect on merge.

- **Covers:** the base image digest in the Dockerfile, Go modules, and the pinned versions
  Flux installs.
- **Vulnerability fixes:** with `osvVulnerabilityAlerts` on, a fix for a vulnerable Go module
  arrives as a PR once one is available. These alerts cover direct Go dependencies only, and
  the sample app starts with none. The base image gets ordinary update PRs instead.
- **Excludes:** the platform pipeline references. Conforma accepts only the pipeline digests
  its policy lists, so updating a reference alone would fail the release gate. The platform
  changes the reference and the policy together.

## Local setup and teardown

- **Prerequisites:** a Docker-compatible container runtime, kind, kubectl, git, the `flux`
  CLI, and a GitHub account for the fork.
- **Setup:**
  1. Fork the repository.
  2. Create the two GitHub tokens listed under [Credentials](#credentials).
  3. Run the bootstrap command. It creates the cluster, the keys and the registry trust, then
     installs Flux, which installs everything else from pinned versions in Git.
  4. On the fork, add the deploy key, the [branch rules](#branch-rules-on-the-fork), and a
     webhook that points at the relay. The bootstrap command prints the values to use.
- **Open the app:** `kubectl port-forward` to its Service.
- **Outside the laptop:** GitHub, and the webhook relay. Channels on a public relay such as
  smee.io are unauthenticated: anyone who has the channel's URL can read the webhook payloads
  passing through it. Only the webhook secret protects the pipeline, since Pipelines-as-Code
  rejects events that aren't signed with it. Someone who captured a signed event could
  resend it, which would only repeat a run for a commit already in the fork. That is acceptable
  for local development with a public fork, and not for production. gosmee can also run as a
  private relay with protected channels, but that needs a public host.
- **Downloaded:** container images, pinned manifests and charts, and vulnerability data.
- **Teardown:** delete the cluster, which destroys the signing key and the Harbor accounts.
  Then, on GitHub, revoke both tokens and delete the deploy key and the webhook. The branch
  rules can stay for the next run or be deleted with the fork.
- **Starting again with the same fork:** the release branch still names the last released
  digest, which the new, empty Harbor doesn't have and the new key didn't sign. Flux reports a failed deployment until the
  first merge produces a new release commit. That is expected.

## Acceptance criteria

The first ten are the criteria in issue #8. The last was proposed in its discussion.

| Criterion | Where the design meets it |
| --- | --- |
| A contributor can run the example using documented prerequisites and commands | [Local setup and teardown](#local-setup-and-teardown); the exact commands come with the implementation |
| CI builds and tests the sample application | Build pipeline, on every pull request and merge |
| CI publishes an OCI image to a configured registry | Merge runs push to Harbor by digest; the registry address is a pipeline parameter |
| The deployment references an immutable image digest | The release commit pins the digest, and Kyverno rejects tag references |
| A Git change triggers reconciliation to the local cluster | Flux applies each new commit on the release branch |
| The deployed application is accessible and its health can be verified | `kubectl port-forward` to the app, and [Verify the deployment](#verify-the-deployment) |
| The pipeline performs a basic vulnerability scan | Grype, on every pull request and merge |
| The workflow includes at least one Mermaid architecture diagram | [Architecture](#architecture) |
| Documentation identifies relevant SSDF practices | SIG task column in [Component choices](#component-choices) |
| The workflow can be cleaned up and reproduced from scratch | Teardown deletes the cluster and revokes its credentials; setup creates new ones |
| The release verifies signed evidence for the digest and blocks when it is missing, invalid or records a failed check | Conforma, before the release commit |

## Open questions

Still open, for the SIG to decide:

1. **Where does the runnable example live?** In this repository, or in a dedicated one with its
   own maintainers and releases? The charter lists golden path templates as a deliverable and
   maintaining tooling as out of scope.
2. **How are golden paths organized?** By developer journey, by platform capability, or both?
   This page sits at the root of `golden-paths/`, next to empty `build/`, `deploy/`, `release/`
   and `test/` folders. An end-to-end path like this one crosses all four.
3. **Harbor or zot for the first slice?** Harbor matches the reference architecture. zot would
   need fewer resources on a laptop. The first working run should measure this.

Proposed answers to the issue's other questions:

- **One GitOps controller?** Yes, Flux CD, with Argo CD as the documented swap.
- **What becomes executable first?** The path on this page, from pull request to verified
  deployment.
- **How much runs locally?** Everything except GitHub and the webhook relay.

## Assumptions and limitations

- One cluster stands in for build, release and production, separated by namespaces. That
  shows the flow; it isn't production isolation.
- In a personal fork the developer also administers the repository. The split between
  developer and platform is shown by which credential can push the release branch, not
  enforced against the repository owner, who can change the branch rules.
- Three things need proving first in implementation, because later steps depend on them:
  - Pipeline pods, Kyverno and the node's container runtime can all reach and trust Harbor as
    [described above](#registry-access-and-trust).
  - Chains, Harbor, Conforma and Kyverno all work with the same signature format. Two open
    Kyverno bugs shape the design: it can refuse key-signed provenance that isn't in a
    transparency log ([#19081](https://github.com/kyverno/kyverno/issues/19081)), so Kyverno
    checks only the image signature here; and it can't read bundles from a plain-HTTP registry
    ([#18349](https://github.com/kyverno/kyverno/issues/18349)), so Harbor uses TLS.
  - The release branch rule accepts the deploy key as its only exception. GitHub's API offers
    this, but its guide to creating rules doesn't list deploy keys for github.com.
- Conforma's ready-made rules mostly target Konflux's pipelines, so the example needs a
  small release policy of its own.
- Signing uses a key held in the cluster. Keyless signing and a transparency log are out, as
  in the reference architecture.
- A newly published vulnerability in the base image or a dependency can fail a run that
  passed the day before.
- Laptop resource needs are unknown until the first working run.
