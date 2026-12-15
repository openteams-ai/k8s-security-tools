# Decision guide: problem → tool

Pick the first tool in each row unless the notes say otherwise. Links and details for every tool are
in the [README table](../README.md#the-table).

## Cloud account (AWS)

| Question | Use | Then / alternatively |
|---|---|---|
| "Are we compliant with CIS / FSBP / SOC 2?" | **Prowler** | **Steampipe + Powerpipe** for custom dashboards; **AWS Security Hub** if you want it managed |
| "Fix or flag bad resources automatically" | **Cloud Custodian** | |
| "Is anything shared outside the account?" | **AWS IAM Access Analyzer** (free analyzer) | **Prowler** |
| "Which IAM policies are dangerous?" | **Cloudsplaining** | **Parliament** in CI for policy linting |
| "Can principal X become admin?" | **PMapper** | **Cartography** queries |
| "What can these leaked/pod credentials reach?" | **CloudFox** | **Pacu** (authorized testing only) |
| "Which permissions are granted but never used?" | **CloudTracker** | Access Analyzer unused-access (paid) |
| "Show me every X with property Y" | **Steampipe + Powerpipe** | **CloudQuery**, **Cartography** |
| "Is someone attacking us right now?" | **Amazon GuardDuty** | **Falco** CloudTrail plugin, **Sigma** rules |
| "Where is our sensitive data?" | **Amazon Macie** (paid) | **Prowler** S3/RDS checks + **Microsoft Presidio**. Free options are weak here |

## Kubernetes

| Question | Use | Then / alternatively |
|---|---|---|
| "How does the cluster score against NSA/CIS/MITRE?" | **Kubescape** | **hardeneks** for EKS-specific guidance |
| "Continuous CVE + config reports per workload" | **Trivy Operator** | **Kubescape** operator |
| "Lint charts/manifests before merge" | **KubeLinter** | **Kubescape**, **Checkov**, **Polaris** |
| "Block bad manifests at admission" | **ValidatingAdmissionPolicy** (built-in) | **Kyverno** (mutation, generation, image verification), **OPA Gatekeeper** |
| "Who can do what? (RBAC)" | **rbac-tool** | **Trivy Operator** RbacAssessmentReports |
| "Can a tenant namespace reach another tenant?" | **NamespaceHound** + PEACH review | **KubeHound** |
| "Which pods can become cluster-admin / escape to the node?" | **KubeHound** | |
| "Detect shells, crypto-miners, odd syscalls at runtime" | **Falco** | **Tetragon** (enforcement), **Kubescape** node-agent, **GuardDuty** Runtime Monitoring |
| "Lock a workload to known behaviour" | **KubeArmor** | **Security Profiles Operator**, **Tetragon** |
| "Investigate a live pod" | **Inspektor Gadget** | **Tracee** |
| "Deprecated APIs before an upgrade?" | **Pluto** | |
| "One box with a UI for all of the above" | **StackRox** | **NeuVector**. Heavy; worth it with several clusters |

## Code, images, CI

| Question | Use | Then / alternatively |
|---|---|---|
| "CVEs in our images?" | **Trivy** | **Grype + Syft** as a second opinion |
| "CVEs in dependencies / lockfiles?" | **OSV-Scanner** | `trivy fs` |
| "Track SBOMs across all products over time" | **OWASP Dependency-Track** | **GUAC** |
| "Patch an image we can't rebuild" | **Copacetic** | |
| "Suppress false-positive CVEs properly" | **vexctl** | |
| "Terraform misconfig?" | **Checkov** | `trivy config`, **KICS**, **TFLint** (correctness) |
| "Custom org rules on Terraform plan / Helm output" | **Conftest** | **CloudFormation Guard** |
| "Secrets in git?" | **Gitleaks** (pre-commit + CI) | `trufflehog --only-verified` for history |
| "SAST?" | **Semgrep CE** | **Opengrep** |
| "Are our GitHub Actions workflows exploitable?" | **zizmor** | **actionlint**, **OpenSSF Scorecard** |
| "Is this third-party repo/chart trustworthy?" | **OpenSSF Scorecard** | **malcontent** on the release artifacts |
| "Sign and verify images" | **Sigstore cosign** | enforce with **Kyverno** / **Sigstore policy-controller** / **Connaisseur** |

## Outside-in, validation, triage

| Question | Use | Then / alternatively |
|---|---|---|
| "What do we expose to the internet?" | **subfinder + httpx + naabu** → **Nuclei** | **OWASP Amass**, **ZAP** for web apps |
| "Would we detect a real attack?" | **Stratus Red Team** | **Peirates** (inside a pod) |
| "One queue for all findings, with dedup and SLAs" | **DefectDojo** | Prowler App, **AWS Security Hub** |
| "Attack paths across cloud + K8s + GitHub" | **Cartography** | **Fix Inventory** |
| "LLM app security testing" | **promptfoo** | **garak** |
