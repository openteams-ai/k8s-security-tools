# k8s-security: free tools that cover what Wiz does

A lookup table of **free and open-source cloud and Kubernetes security tools**, grouped by job and
mapped to the Wiz (CNAPP) capability each one replaces. Use it to find tools that can improve your
infrastructure, or to answer "is there a free X?".

| Also in this repo | |
|---|---|
| [docs/wiz-deep-dive.md](docs/wiz-deep-dive.md) | What Wiz does, how it works, and where free tools fall short |
| [docs/decision-guide.md](docs/decision-guide.md) | Problem → tool ("can a tenant namespace reach another tenant?") |
| [scripts/update-status.py](scripts/update-status.py) | Refreshes the Status, Last release, Last commit and Stars columns from GitHub (runs weekly in Actions) |

## If you only do five things

1. **Prowler** against every AWS account, weekly, from a read-only role. *(CSPM, CIEM, compliance)*
2. **Trivy Operator** or **Kubescape** in every cluster. *(vulnerabilities, KSPM, RBAC)*
3. **Checkov / Trivy + kube-linter + zizmor + Gitleaks** in CI. *(Wiz Code)*
4. **Falco** (or GuardDuty Runtime Monitoring) for runtime, **GuardDuty** for CloudTrail. *(Wiz Defend)*
5. **IAM Access Analyzer** (free analyzer) + **Cloudsplaining** once a quarter. *(CIEM)*

Then add **Cartography / KubeHound** for attack paths, and **DefectDojo** once there are enough
findings to need one queue.

## How to read the table

- **⭐ bold**: start here; low regret for any AWS/EKS stack.
- Plain: useful, pick by need.
- ~~Struck through~~: archived, deprecated or superseded; the Notes column names the replacement.
- **Status**, **Last release**, **Last commit** and **Stars** are filled in from GitHub every Monday
  by [a workflow](.github/workflows/update-status.yml) (last checked **2026-12-28**). Status comes
  from the last commit on the default branch: `active` within 6 months · `slow` 6-12 months ·
  `stale` over a year · `archived` on GitHub. `deprecated` (maintainers point elsewhere) and
  `managed` (an AWS service: not free, usually cheap) are set by hand.
- **Replaces (Wiz)**: CSPM, KSPM, CIEM, Vuln mgmt, DSPM, Security Graph and ASM are parts of Wiz
  Cloud; Wiz Code is the shift-left product; Wiz Defend / Sensor is runtime and cloud detection;
  Issues is Wiz's prioritized findings queue.

**Jump to:** [Cloud posture and compliance (CSPM)](#cloud-posture-and-compliance-cspm) · [Inventory, security graph and attack paths](#inventory-security-graph-and-attack-paths) · [Cloud IAM / entitlements (CIEM)](#cloud-iam--entitlements-ciem) · [Kubernetes RBAC and tenant isolation](#kubernetes-rbac-and-tenant-isolation) · [Vulnerabilities and SBOM](#vulnerabilities-and-sbom) · [Kubernetes posture (KSPM)](#kubernetes-posture-kspm) · [Kubernetes admission control](#kubernetes-admission-control) · [Runtime detection (eBPF sensors)](#runtime-detection-ebpf-sensors) · [Cloud threat detection (CloudTrail, audit logs)](#cloud-threat-detection-cloudtrail-audit-logs) · [Infrastructure as code](#infrastructure-as-code) · [Static analysis (SAST)](#static-analysis-sast) · [Secrets](#secrets) · [Supply chain, CI and signing](#supply-chain-ci-and-signing) · [Sensitive data (DSPM)](#sensitive-data-dspm) · [External attack surface (ASM)](#external-attack-surface-asm) · [AI / LLM security](#ai--llm-security) · [Findings aggregation and triage](#findings-aggregation-and-triage) · [Attack simulation and detection testing](#attack-simulation-and-detection-testing) · [Incident response](#incident-response) · [Reference material](#reference-material)

## The table

### Cloud posture and compliance (CSPM)

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| **[Prowler](https://github.com/prowler-cloud/prowler)** ⭐ | Hundreds of checks and compliance frameworks (CIS, AWS FSBP, NIST 800-53, SOC 2, PCI, HIPAA, ISO 27001) for AWS/Azure/GCP/Kubernetes/M365/GitHub, with a self-hostable web app (Prowler App) for findings. | CSPM, CIEM, KSPM, Issues | active | 5.55.0 (2026-12-11) | 2026-12-21 | 15.5k | The closest single OSS substitute for Wiz CSPM. |
| [Cloud Custodian](https://github.com/cloud-custodian/cloud-custodian) | CNCF policy-as-code engine for cloud resources: YAML policies that find AND remediate (tag, stop, delete, notify), runnable on a schedule or event-driven via Lambda. | CSPM, Issues | active | 0.9.53.0 (2026-10-01) | 2026-12-22 | 6.1k | Use for automated guardrails (e.g. "untagged/unencrypted/public resources get flagged or fixed"). |
| [Steampipe + Powerpipe](https://github.com/turbot/steampipe) | Query cloud APIs with SQL (Steampipe), then run benchmark "mods" and dashboards (Powerpipe), e.g. aws-compliance (CIS, FSBP, NIST) and aws-insights. | CSPM, Security Graph | active | v2.6.0 (2026-12-08) | 2026-12-22 | 8.1k | The CLI is AGPL; the mods (turbot/steampipe-mod-aws-compliance) are Apache-2.0. |
| [AWS Security Hub CSPM + AWS Config](https://aws.amazon.com/security-hub/) | AWS-native posture checks (FSBP, CIS) and findings aggregation from GuardDuty, Inspector, Macie and Access Analyzer. | CSPM, Issues | managed | n/a | n/a | n/a | AWS service, usage-priced. Not free, but often far cheaper than any commercial CNAPP. |
| [CloudSploit](https://github.com/aquasecurity/cloudsploit) | Aqua's open-source cloud misconfiguration scanner. | CSPM | active | v3.9.0 (2024-09-24) | 2026-09-22 | 3.8k |  |
| ~~[ScoutSuite](https://github.com/nccgroup/ScoutSuite)~~ | Multi-cloud audit tool producing an offline HTML report. | CSPM | stale | 5.14.0 (2024-05-10) | 2024-05-10 | 7.9k | Last release 5.14.0 (May 2024), last push Sept 2025. Use **Prowler** instead. |

### Inventory, security graph and attack paths

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| [Cartography](https://github.com/cartography-cncf/cartography) | CNCF project (originally Lyft) that loads cloud, Kubernetes, IdP and GitHub assets and their relationships into Neo4j. | Security Graph, CIEM | active | 0.146.0 (2026-12-21) | 2026-12-27 | 4.3k | You build the "toxic combination" queries yourself; nothing is prioritized for you. |
| [KubeHound](https://github.com/DataDog/KubeHound) | Builds a graph of Kubernetes attack paths (container escape, token theft, RBAC abuse, node-to-cluster pivot) and answers "which pods can become cluster-admin?". | Security Graph, KSPM | active | v1.6.7 (2025-11-14) | 2026-11-17 | 1k | The best OSS answer to Wiz's attack-path view, inside a cluster. |
| [CloudQuery](https://github.com/cloudquery/cloudquery) | ELT framework that syncs cloud APIs into Postgres/other databases for SQL inventory and policy queries. | Security Graph | active | plugins-destination-snowflake-v5.5.2 (2026-12-22) | 2026-12-26 | 6.6k | Some plugins and the hub require a CloudQuery account; check licensing per plugin. |
| [Fix Inventory](https://github.com/someengineering/fixinventory) | Graph-based cloud asset inventory with a search language and built-in security benchmarks (formerly Resoto). | Security Graph, CSPM | active | 4.2.0 (2024-12-05) | 2026-12-11 | 2.1k |  |
| ~~[awspx](https://github.com/ReversecLabs/awspx)~~ | Graph visualization of AWS IAM effective access and attack paths. | Security Graph | stale | v1.3.4 (2021-08-25) | 2021-08-25 | 1k | Use **Cartography** instead. |
| ~~[CloudMapper](https://github.com/duo-labs/cloudmapper)~~ | AWS network visualization and audit. | Security Graph | stale | 2.10.0 (2021-11-04) | 2023-11-30 | 6.3k | Use **Cartography** instead. |

### Cloud IAM / entitlements (CIEM)

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| **[AWS IAM Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html)** ⭐ | External-access analyzer (free) flags S3 buckets, roles, KMS keys, etc. shared outside the account. | CIEM, DSPM | managed | n/a | n/a | n/a | AWS service, usage-priced. Enable the free external-access analyzer in every region you use. |
| **[Cloudsplaining](https://github.com/salesforce/cloudsplaining)** ⭐ | Reads `aws iam get-account-authorization-details` and reports least-privilege violations: privilege escalation, data exfiltration, resource exposure, infrastructure modification, with an HTML report. | CIEM | active | 0.9.1 (2026-06-14) | 2026-12-25 | 2.3k |  |
| [CloudFox](https://github.com/BishopFox/cloudfox) | Attacker's-eye situational awareness: enumerates role trusts, secrets, endpoints, env vars, permissions and "what can this principal reach" from a given set of credentials. | CIEM, Security Graph | active | v2.0.5 (2026-05-26) | 2026-11-02 | 2.7k | Run it with the credentials a pod or CI job actually has, to see the blast radius of that identity. |
| [CloudTracker](https://github.com/duo-labs/cloudtracker) | Compares granted IAM permissions with those actually used in CloudTrail to find over-privileged principals. | CIEM | stale | 2.1.5 (2020-03-21) | 2021-03-26 | 911 |  |
| [Parliament](https://github.com/duo-labs/parliament) | Lints IAM policy documents for malformed statements and risky patterns; good in CI on Terraform-rendered policies. | CIEM, Wiz Code | stale | 1.64 (2025-03-18) | 2025-04-25 | 1.1k |  |
| [Principal Mapper (PMapper)](https://github.com/nccgroup/PMapper) | Graphs IAM principals and finds privilege-escalation paths between them ("can X become admin?"). | CIEM, Security Graph | stale | v1.1.5 (2022-01-13) | 2022-02-03 | 1.6k | No push since Aug 2024, but the escalation logic still works for most cases. |

### Kubernetes RBAC and tenant isolation

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| [NamespaceHound](https://github.com/wiz-sec-public/namespacehound) | Wiz's open-source tool for finding namespace-crossing risks (RBAC, network, shared resources) in multi-tenant Kubernetes clusters, built to accompany the PEACH tenant-isolation framework. | KSPM | stale | none | 2025-01-02 | 117 | Directly relevant to namespace-per-tenant SaaS. |
| [rbac-tool](https://github.com/alcideio/rbac-tool) | kubectl plugin: visualize RBAC, `who-can`, policy-rules per subject, and generate least-privilege Roles. | KSPM, CIEM | stale | v1.20.0 (2024-10-29) | 2024-10-29 | 1.1k | Last push Feb 2025, but RBAC semantics are stable and it still works on current clusters. |
| [KubiScan](https://github.com/cyberark/KubiScan) | Finds risky RBAC permissions and the pods/subjects that hold them. | KSPM | stale | v1.6 (2023-06-27) | 2025-05-25 | 1.4k |  |
| ~~[kubectl-who-can](https://github.com/aquasecurity/kubectl-who-can)~~ | Shows which subjects can perform a verb on a resource. | KSPM | stale | v0.4.0 (2022-02-15) | 2022-02-15 | 926 | Use **rbac-tool** instead. |

### Vulnerabilities and SBOM

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| **[Trivy](https://github.com/aquasecurity/trivy)** ⭐ | All-in-one scanner: OS and language vulns in images, filesystems and repos; IaC misconfig (absorbed tfsec); secrets; licenses; SBOM (CycloneDX/SPDX); Kubernetes cluster scan. | Vuln mgmt, Wiz Code, KSPM | active | v0.77.0 (2026-12-01) | 2026-12-15 | 40.3k | Run it as a shared server (`trivy server`) and point Trivy Operator and CI clients at it to share one vulnerability DB. |
| **[Trivy Operator](https://github.com/aquasecurity/trivy-operator)** ⭐ | Continuously scans running workloads and writes results as CRDs: VulnerabilityReport, ConfigAuditReport, RbacAssessmentReport, ExposedSecretReport, InfraAssessmentReport, SBOMReport. | Vuln mgmt, KSPM | active | v0.37.0 (2026-12-07) | 2026-12-07 | 2k | Helm-installable via ArgoCD. |
| [Grype + Syft](https://github.com/anchore/grype) | Syft generates SBOMs; Grype matches SBOMs or images against vuln data. | Vuln mgmt, Wiz Code | active | v0.124.0 (2026-12-17) | 2026-12-25 | 13.6k |  |
| [OSV-Scanner](https://github.com/google/osv-scanner) | Google's SCA scanner against OSV.dev; lockfiles, SBOMs, container images, guided remediation for npm/Maven. | Wiz Code | active | v2.8.1 (2026-12-22) | 2026-12-23 | 11.9k |  |
| [OWASP Dependency-Track](https://github.com/DependencyTrack/dependency-track) | SBOM-driven component analysis platform: ingest CycloneDX SBOMs, continuously re-evaluate against new CVEs, policy engine, VEX, portfolio view. | Wiz Code, Issues | active | 5.2.3 (2026-12-09) | 2026-12-21 | 4.7k | Good as an organization-wide SBOM portfolio. |
| [Clair](https://github.com/quay/clair) | Registry-side container image vulnerability indexer (powers Quay). | Vuln mgmt | active | v4.9.0 (2025-12-10) | 2026-12-14 | 11.1k |  |
| [Copacetic (copa)](https://github.com/project-copacetic/copacetic) | CNCF tool that patches OS-package vulns directly into an existing image from a Trivy report, without a rebuild. | Vuln mgmt | active | v0.16.0 (2026-12-17) | 2026-12-22 | 1.8k | Useful for third-party images you cannot rebuild (e.g. platform charts' images). |
| [GUAC](https://github.com/guacsec/guac) | Graph of SBOMs, attestations and vuln data across an organization ("which deployed images include log4j?"). | Wiz Code, Security Graph | active | v1.1.0 (2026-03-13) | 2026-12-25 | 1.6k |  |
| [vexctl (OpenVEX)](https://github.com/openvex/vexctl) | Create and apply VEX statements ("not affected because...") so scanners stop reporting non-exploitable CVEs. | Vuln mgmt | active | v0.4.4 (2026-06-16) | 2026-12-07 | 223 |  |
| ~~[OpenClarity (formerly VMClarity / KubeClarity)](https://github.com/openclarity/openclarity)~~ | Was the only OSS attempt at Wiz-style agentless snapshot scanning of VMs/disks. | Vuln mgmt | archived | v1.1.3 (2025-02-05) | 2026-02-10 | 1.5k | Use **Trivy** instead. |

### Kubernetes posture (KSPM)

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| **[Kubescape](https://github.com/kubescape/kubescape)** ⭐ | CNCF KSPM platform: NSA/CISA, MITRE ATT&CK and CIS frameworks for clusters and manifests/Helm, image scanning, RBAC visualization, and (via the operator's node-agent) eBPF runtime anomaly detection and network-policy generation. | KSPM, Vuln mgmt, Wiz Defend / Sensor | active | v4.0.23 (2026-12-17) | 2026-12-27 | 12.1k | Can scan rendered Helm output in CI and the live cluster in the same framework. |
| [hardeneks](https://github.com/aws-samples/hardeneks) | Checks an EKS cluster against the AWS EKS Best Practices Guide (security, reliability, cluster autoscaling). | KSPM | active | v1.1.1 (2026-07-24) | 2026-12-23 | 958 |  |
| [KubeLinter](https://github.com/stackrox/kube-linter) | Fast static linter for Kubernetes YAML and Helm charts; good fit for chart-ci. | KSPM, Wiz Code | active | v0.8.3 (2026-03-10) | 2026-12-23 | 3.5k |  |
| [Polaris](https://github.com/FairwindsOps/polaris) | Workload best-practice checks (security context, resources, probes) as dashboard, CI check or admission webhook. | KSPM | active | v10.2.9 (2026-12-17) | 2026-12-24 | 3.4k |  |
| [kube-bench](https://github.com/aquasecurity/kube-bench) | Runs the CIS Kubernetes Benchmark (incl. EKS profile) node checks as a Job. | KSPM | active | v0.17.0 (2026-11-30) | 2026-11-30 | 8.3k | On managed nodes (EKS Auto Mode / Bottlerocket) most node checks are AWS's responsibility; limited value. |
| [kubesec](https://github.com/controlplaneio/kubesec) | Risk score for a single workload manifest. | KSPM | active | v2.15.0 (2026-10-08) | 2026-12-24 | 1.5k |  |
| [NeuVector](https://github.com/neuvector/neuvector) | SUSE's open-source container security platform; L7 network firewall, runtime protection, vuln scanning, admission. | KSPM, Vuln mgmt, Wiz Defend / Sensor | active | v5.7.0 (2026-11-20) | 2026-12-24 | 1.4k |  |
| [Pluto](https://github.com/FairwindsOps/pluto) | Finds deprecated/removed Kubernetes API versions in manifests, Helm releases and charts before an upgrade. | KSPM | active | v5.24.7 (2026-12-10) | 2026-12-24 | 2.6k |  |
| [Popeye](https://github.com/derailed/popeye) | Live-cluster sanitizer for stale, misconfigured or risky resources (unused secrets, missing probes, etc.). | KSPM | stale | v0.22.1 (2025-01-28) | 2025-04-14 | 6.5k |  |
| [StackRox (upstream of Red Hat ACS)](https://github.com/stackrox/stackrox) | Full open-source Kubernetes security platform: vuln management, config risk, network graph, runtime detection, admission policies, compliance, with a real UI. | KSPM, Vuln mgmt, Wiz Defend / Sensor, Issues | active | 5.0.2 (2026-12-13) | 2026-12-26 | 1.3k | Heavy (Central + Scanner + Sensor + Collector). |
| ~~[kubeaudit](https://github.com/Shopify/kubeaudit)~~ | Workload security auditor. | KSPM | archived | v0.22.2 (2024-08-21) | 2024-08-21 | 1.9k | Use **Kubescape** instead. |

### Kubernetes admission control

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| **[Kubernetes ValidatingAdmissionPolicy (built-in)](https://kubernetes.io/docs/reference/access-authn-authz/validating-admission-policy/)** ⭐ | In-tree CEL-based admission policies (GA since 1.30). | KSPM | active | n/a | n/a | n/a | Use it for simple deny rules before adding Kyverno or Gatekeeper. |
| [Kyverno](https://github.com/kyverno/kyverno) | CNCF policy engine with YAML/CEL policies: validate, mutate, generate, clean up, and verify image signatures (cosign/notation). | KSPM, Wiz Code | active | v1.20.0 (2026-11-12) | 2026-12-25 | 8.5k | Native ValidatingAdmissionPolicy covers simple deny rules; add Kyverno for mutation, generation or verifyImages. |
| [Connaisseur](https://github.com/sse-secure-systems/connaisseur) | Lightweight admission controller verifying image signatures (cosign, Notary). | Wiz Code | active | v3.14.1 (2026-11-27) | 2026-11-27 | 484 |  |
| [Kubewarden](https://github.com/kubewarden/adm-controller) | CNCF admission controller where policies are WebAssembly modules (write in Rego, Go, Rust, CEL...). | KSPM | active | v1.40.0 (2026-12-21) | 2026-12-22 | 251 |  |
| [OPA Gatekeeper](https://github.com/open-policy-agent/gatekeeper) | OPA/Rego-based admission controller with audit mode and a shared policy library. | KSPM | active | v3.24.0 (2026-12-09) | 2026-12-23 | 4.3k |  |
| [Sigstore policy-controller](https://github.com/sigstore/policy-controller) | Admission controller that enforces cosign signatures/attestations on images. | Wiz Code | active | v0.15.1 (2026-03-26) | 2026-11-24 | 186 |  |

### Runtime detection (eBPF sensors)

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| **[Falco (+ Falcosidekick)](https://github.com/falcosecurity/falco)** ⭐ | CNCF graduated runtime threat detection: eBPF syscall rules (shell in container, sensitive file read, unexpected outbound), plus plugins for Kubernetes audit logs and AWS CloudTrail. | Wiz Defend / Sensor | active | 0.45.2 (2026-10-29) | 2026-12-09 | 9.8k | The OSS answer to the Wiz Runtime Sensor. |
| [Tetragon](https://github.com/cilium/tetragon) | Cilium's eBPF security observability and enforcement: process exec, file and network events with Kubernetes identity, and in-kernel enforcement (kill the process) via TracingPolicies. | Wiz Defend / Sensor | active | v1.8.0 (2026-10-30) | 2026-12-27 | 5.4k | Works without Cilium as the CNI. |
| [Cilium Hubble](https://github.com/cilium/hubble) | Network flow observability (service map, dropped flows, DNS) for clusters running Cilium. | Wiz Defend / Sensor | active | v1.20.6 (2026-12-21) | 2026-12-21 | 4.4k | Requires Cilium as CNI; not applicable on clusters using the cloud provider's CNI (e.g. EKS Auto Mode). |
| [Inspektor Gadget](https://github.com/inspektor-gadget/inspektor-gadget) | eBPF "gadgets" for live investigation (trace exec, network, DNS, file opens) and generating seccomp/network policies. | Wiz Defend / Sensor | active | v0.59.1 (2026-12-11) | 2026-12-23 | 3k |  |
| [KubeArmor](https://github.com/kubearmor/KubeArmor) | CNCF runtime enforcement (LSMs - AppArmor/BPF-LSM/SELinux) to allow-list process, file and network behaviour per workload. | Wiz Defend / Sensor | active | v1.7.9-rc3 (2026-12-24) | 2026-12-24 | 2.7k |  |
| [Security Profiles Operator](https://github.com/kubernetes-sigs/security-profiles-operator) | Records and distributes seccomp/AppArmor/SELinux profiles as CRDs. | Wiz Defend / Sensor | active | v1.1.3 (2026-12-01) | 2026-12-18 | 890 |  |
| [Tracee](https://github.com/aquasecurity/tracee) | Aqua's eBPF runtime security and forensics tool with behavioral signatures. | Wiz Defend / Sensor | active | v0.24.1 (2025-11-19) | 2026-09-29 | 4.7k |  |

### Cloud threat detection (CloudTrail, audit logs)

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| [Amazon GuardDuty (incl. EKS Protection / Runtime Monitoring)](https://aws.amazon.com/guardduty/) | Managed threat detection on CloudTrail, VPC flow logs, DNS, EKS audit logs, S3 data events and (optionally) an eBPF runtime agent. 30-day free trial; usage-priced after. | Wiz Defend / Sensor | managed | n/a | n/a | n/a | AWS service, usage-priced. For a single account it is typically cheap and is the lowest-effort CDR you can get on AWS. |
| [Elastic detection-rules](https://github.com/elastic/detection-rules) | Large, well-tested rule set (AWS, Kubernetes) usable as reference even outside Elastic. | Wiz Defend / Sensor | active | dev-v3.0.0 (2026-09-25) | 2026-12-23 | 3.1k |  |
| [Sigma rules](https://github.com/SigmaHQ/sigma) | Vendor-neutral detection rules (incl. AWS CloudTrail and Kubernetes audit) convertible to Loki, Elastic, Splunk, etc. | Wiz Defend / Sensor | active | r2026-07-01 (2026-07-09) | 2026-12-22 | 11.8k |  |
| [Wazuh](https://github.com/wazuh/wazuh) | Open-source SIEM/XDR with CloudTrail, GuardDuty and Kubernetes audit ingestion, FIM and compliance dashboards. | Wiz Defend / Sensor, CSPM | active | v5.0.0 (2026-12-15) | 2026-12-23 | 18.5k | A full SIEM; justified only if you need log retention and correlation beyond GuardDuty + Falco. |

### Infrastructure as code

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| **[Checkov](https://github.com/bridgecrewio/checkov)** ⭐ | Policy-as-code scanner for Terraform (plan and HCL, with module resolution), Helm, Kubernetes, Dockerfile, CloudFormation and GitHub Actions workflows; graph-based cross-resource checks. | Wiz Code | active | 3.4.15 (2026-12-13) | 2026-12-13 | 9.2k |  |
| [TFLint (+ AWS ruleset)](https://github.com/terraform-linters/tflint) | Terraform/OpenTofu linter; the AWS plugin catches invalid instance types and provider-specific mistakes. | Wiz Code | active | v0.66.0 (2026-11-08) | 2026-12-28 | 5.9k |  |
| [CloudFormation Guard](https://github.com/aws-cloudformation/cloudformation-guard) | AWS policy-as-code DSL for CloudFormation, Terraform plan JSON and Kubernetes YAML. | Wiz Code | active | 3.4.0 (2026-11-24) | 2026-12-16 | 1.4k |  |
| [Conftest (+ OPA)](https://github.com/open-policy-agent/conftest) | Write your own Rego tests against any structured config (Terraform plan JSON, Helm output, ArgoCD apps). | Wiz Code | active | v0.71.1 (2026-10-06) | 2026-12-16 | 3.3k |  |
| [KICS](https://github.com/Checkmarx/kics) | Checkmarx's IaC scanner with a very large query set (Rego) across Terraform, K8s, Helm, Ansible, Docker, etc. | Wiz Code | active | v2.2.3 (2026-12-04) | 2026-12-21 | 2.8k |  |
| ~~[Terrascan](https://github.com/tenable/terrascan)~~ | IaC scanner, archived by Tenable in Nov 2025. | Wiz Code | archived | v1.19.9 (2024-09-18) | 2025-11-20 | 5.2k | Use **Checkov** instead. |
| ~~[tfsec](https://github.com/aquasecurity/tfsec)~~ | Terraform security scanner. | Wiz Code | deprecated | v1.28.14 (2025-05-02) | 2025-05-02 | 7.1k | Use **Trivy** instead. |

### Static analysis (SAST)

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| [Semgrep CE](https://github.com/semgrep/semgrep) | Pattern-based multi-language SAST with a large community rule registry; easy custom rules. | Wiz Code | active | v1.190.0 (2026-12-17) | 2026-12-17 | 18.6k | CE lacks cross-file dataflow and some rules are under a non-OSS rules license; see Opengrep. |
| [Opengrep](https://github.com/opengrep/opengrep) | Community fork of Semgrep CE (2025) restoring features moved out of the open-source engine. | Wiz Code | active | v2.2.0 (2026-12-16) | 2026-12-24 | 3.6k |  |

### Secrets

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| **[Gitleaks](https://github.com/gitleaks/gitleaks)** ⭐ | Fast regex/entropy secret scanner for git history, directories and stdin; pre-commit hook and CI. | Wiz Code | active | v8.30.1 (2026-03-21) | 2026-10-23 | 32.2k |  |
| [TruffleHog](https://github.com/trufflesecurity/trufflehog) | Secret scanner with 800+ detectors that VERIFIES secrets against the provider (live vs dead), across git, S3, images, Slack, etc. | Wiz Code | active | v3.101.0 (2026-12-22) | 2026-12-24 | 30.4k |  |
| [detect-secrets](https://github.com/Yelp/detect-secrets) | Baseline-file approach to secret detection, good for adopting in a repo with existing noise. | Wiz Code | slow | v1.5.0 (2024-05-06) | 2026-04-02 | 4.7k |  |

### Supply chain, CI and signing

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| **[zizmor](https://github.com/zizmorcore/zizmor)** ⭐ | Static analysis for GitHub Actions: template injection, `pull_request_target` abuse, credential persistence, unpinned actions, excessive permissions, OIDC misuse. | Wiz Code | active | v1.33.1 (2026-11-22) | 2026-12-28 | 7.4k | Critical where workflows can assume a privileged AWS role through GitHub OIDC. |
| [actionlint](https://github.com/rhysd/actionlint) | Lints workflow syntax, expressions and shell (via shellcheck); catches some injection patterns. | Wiz Code | slow | v1.7.12 (2026-03-30) | 2026-04-19 | 4.5k |  |
| [OpenSSF Scorecard](https://github.com/ossf/scorecard) | Scores a repo's supply-chain hygiene (branch protection, pinned deps, token permissions, SAST, signed releases). | Wiz Code | active | v5.7.0 (2026-11-19) | 2026-12-27 | 6k | Also useful to vet third-party dependencies and Helm charts before adopting them. |
| [Sigstore cosign](https://github.com/sigstore/cosign) | Sign and verify container images and attestations (SBOM, provenance), keyless via GitHub OIDC. | Wiz Code | active | v3.1.7 (2026-12-17) | 2026-12-21 | 6.6k |  |
| [Harden-Runner](https://github.com/step-security/harden-runner) | EDR for GitHub-hosted runners; egress allow-listing and detection of tampering (caught tj-actions, 2025). | Wiz Code, Wiz Defend / Sensor | active | v2.24.1 (2026-12-18) | 2026-12-18 | 1.3k | Free tier for public repos; private repos need the commercial tier for some features. |
| [malcontent](https://github.com/chainguard-dev/malcontent) | Detects malicious or suspicious capabilities in binaries/packages and diffs capability changes between versions. | Wiz Code | active | v1.28.5 (2026-12-11) | 2026-12-18 | 706 |  |
| [OpenSSF Malicious Packages](https://github.com/ossf/malicious-packages) | OSV-format feed of known-malicious open-source packages; consumed by OSV-Scanner. | Wiz Code | active | none | 2026-12-28 | 663 |  |

### Sensitive data (DSPM)

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| [Amazon Macie](https://aws.amazon.com/macie/) | S3 sensitive-data discovery and bucket-level security posture. | DSPM | managed | n/a | n/a | n/a | AWS service, usage-priced. |
| [Microsoft Presidio](https://github.com/data-privacy-stack/presidio) | PII detection and anonymization SDK (text, images, structured data). | DSPM, AI-SPM | active | 2.2.366 (2026-10-27) | 2026-12-27 | 12.9k | OSS DSPM is the weakest area. |

### External attack surface (ASM)

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| [Nuclei](https://github.com/projectdiscovery/nuclei) | Template-based scanner (thousands of community templates) for exposed panels, misconfigs, takeovers and CVEs on internet-facing services. | ASM | active | v3.11.1 (2026-08-08) | 2026-12-27 | 34.1k | Only point it at hosts you own. |
| [OWASP Amass](https://github.com/owasp-amass/amass) | In-depth attack-surface mapping and external asset discovery. | ASM | active | v5.1.3 (2026-10-25) | 2026-10-25 | 15.7k |  |
| [subfinder + httpx + naabu](https://github.com/projectdiscovery/subfinder) | Subdomain discovery, HTTP probing and port scanning; builds the inventory Nuclei scans. | ASM | active | v2.17.0 (2026-10-08) | 2026-12-27 | 15.1k |  |
| [ZAP](https://github.com/zaproxy/zaproxy) | DAST web app scanner (baseline / API / full scans) with GitHub Actions and Docker packaging. | ASM | active | v2.17.1 (2026-11-29) | 2026-12-22 | 16.6k |  |

### AI / LLM security

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| [garak](https://github.com/NVIDIA/garak) | LLM vulnerability scanner (prompt injection, jailbreaks, data leakage, toxicity probes). | AI-SPM | active | v0.18.0 (2026-12-04) | 2026-12-22 | 13.5k |  |
| [promptfoo](https://github.com/promptfoo/promptfoo) | LLM eval and red-teaming framework (OWASP LLM Top 10 plugins) runnable in CI. | AI-SPM | active | 0.128.0 (2026-12-13) | 2026-12-27 | 28.9k | OSS covers AI app testing; nothing open source inventories AI usage across a cloud the way AI-SPM does. |

### Findings aggregation and triage

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| [DefectDojo](https://github.com/DefectDojo/django-DefectDojo) | Findings management: 200+ parsers (Prowler, Trivy, Checkov, Kubescape, Semgrep, Gitleaks, ZAP...), dedup, SLAs, risk acceptance, Jira integration. | Issues | active | 3.6.201 (2026-12-24) | 2026-12-24 | 5.4k | Worth it once you run 4+ scanners; before that, Prowler App + scanner-native reports are enough. |
| [Falcosidekick UI](https://github.com/falcosecurity/falcosidekick-ui) | Web UI for browsing Falco events. | Wiz Defend / Sensor | active | v2.3.1 (2026-06-16) | 2026-12-18 | 147 |  |

### Attack simulation and detection testing

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| [Stratus Red Team](https://github.com/DataDog/stratus-red-team) | "Atomic Red Team for the cloud": detonates MITRE-mapped AWS/Kubernetes attack techniques (with cleanup) to verify GuardDuty/Falco actually alert. | Wiz Defend / Sensor | active | v2.39.0 (2026-12-14) | 2026-12-14 | 2.5k | Run in a sandbox account or with care; some techniques create real resources. |
| [Pacu](https://github.com/RhinoSecurityLabs/pacu) | AWS exploitation framework for authorized pentests (privesc, persistence, enumeration modules). | CIEM | active | v1.7.0 (2026-03-23) | 2026-11-19 | 5.4k |  |
| [Peirates](https://github.com/inguardians/peirates) | Kubernetes penetration tool run from inside a pod (token theft, pivoting, cloud metadata abuse). | KSPM | active | v1.1.35 (2026-11-04) | 2026-11-11 | 1.5k |  |
| ~~[kube-hunter](https://github.com/aquasecurity/kube-hunter)~~ | Kubernetes weakness hunter. | KSPM | deprecated | v0.6.8 (2022-05-18) | 2024-03-19 | 5.1k | Use **Kubescape** instead. |

### Incident response

| Tool | What it does | Replaces (Wiz) | Status | Last release | Last commit | Stars | Notes |
|---|---|---|---|---|---|---|---|
| [Velociraptor](https://github.com/Velocidex/velociraptor) | Endpoint forensics and hunting (VQL). | Wiz Defend / Sensor | active | v0.77.6 (2026-12-22) | 2026-12-28 | 4.7k |  |

## Reference material

| Resource | What | Why |
|---|---|---|
| [AWS EKS Best Practices Guide](https://github.com/aws/aws-eks-best-practices) | AWS's EKS security and operations guide | The baseline; hardeneks automates part of it |
| [PEACH framework](https://peach.wiz.io) | Wiz's tenant-isolation framework for multi-tenant cloud apps | How to review isolation between tenants on shared infrastructure |
| [Cloud Vulnerability DB](https://github.com/wiz-sec/open-cvdb) ([cloudvulndb.org](https://www.cloudvulndb.org)) | Open database of cloud-provider vulnerabilities with no CVE | Track provider-side issues |
| [threats.wiz.io](https://threats.wiz.io) | Catalog of real cloud incidents and attacker techniques | Threat modelling, detection ideas |
| [Wiz CTFs](https://wiz.io/ctf) | Big IAM Challenge, EKS Cluster Games, K8s LAN Party, Prompt Airlines | Hands-on team training |

## Contributing

Edit the table directly; see [CONTRIBUTING.md](CONTRIBUTING.md).
