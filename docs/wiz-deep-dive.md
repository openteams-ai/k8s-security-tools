# Wiz: what it actually does, and what the free world can match

Research date: 2026-12-15. Wiz claims below come from Wiz/Google marketing pages, the AWS Marketplace
listing and third-party reviews; treat them as vendor positioning, not verified behaviour.

## 1. Context

- **Who:** Wiz, Inc., founded 2020 by the team behind Microsoft's Azure Security Center (Adallom
  founders). It became the category-defining CNAPP (Cloud-Native Application Protection Platform).
- **Ownership:** Google announced the acquisition in March 2025 ($32B) and **closed it on
  2026-03-11**. Wiz keeps its brand inside Google Cloud, and Google has said Wiz will stay available on
  AWS, Azure and OCI.
- **Price:** enterprise, quote-based, typically priced per workload. The public AWS Marketplace listing
  shows Wiz Defend as an **add-on to Wiz Advanced at about $18,000** for a listed configuration, and the
  full platform for a mid-size estate commonly runs to six figures a year. "Wiz Go" is a smaller-business
  bundle.

## 2. "The Wiz framework": how the platform works

There's no single published "Wiz framework" document. What people usually mean is Wiz's operating
model, which has four parts:

### 2.1 Agentless-first collection
Wiz connects to each cloud account with a **read-only role** (on AWS a cross-account IAM role) and
reads:
1. **Control-plane APIs**, giving it the config of every resource, IAM policies, network topology and
   Kubernetes API objects.
2. **Workload disk snapshots.** Wiz snapshots the volumes of VMs (and container hosts and serverless
   packages), mounts them in its own scanning infrastructure and inventories OS packages, libraries,
   secrets, malware and sensitive data. No agent is installed. This is the headline feature, and it's
   **point-in-time**: whatever happens between scans goes unseen.

### 2.2 The Security Graph
Everything goes into one graph database: resources, identities, network paths, vulnerabilities,
secrets, data stores, code repos and runtime events. Wiz's main selling point is **correlation**
rather than detection:

> "Toxic combination" = **internet-exposed** + **has a critical exploitable CVE** + **its identity
> can read a bucket holding PII** + **that bucket is unencrypted**.

Each tool alone produces thousands of findings. The graph promotes the few that form a real attack
path into **Issues**, which are prioritized, assigned to an owner (often by tracing back to the
code/IaC that created the resource) and pushed to Jira/Slack.

### 2.3 Shift-left and runtime extensions
- **Wiz Code:** scans IaC, code (SCA, plus AI SAST in preview), secrets and SCM/CI posture, and traces
  a cloud finding back to the commit and line that introduced it ("code-to-cloud").
- **Wiz Defend + Runtime Sensor:** a lightweight **eBPF agent** (DaemonSet / host agent) for
  real-time process, file and network detection, combined with cloud-log detection (CDR) over
  CloudTrail etc., all shown in the same graph context.

### 2.4 Wiz Research as marketing
Wiz runs a well-known research team. Several of its outputs are **free** and worth using even
without buying the product (§5).

## 3. Product map (2026)

| Wiz product | Capability | What it covers |
|---|---|---|
| **Wiz Cloud** | CSPM | Misconfiguration checks; 100+ compliance frameworks (CIS, NIST, SOC 2, PCI, HIPAA, ISO, FedRAMP) |
| | KSPM | Cluster config, CIS Kubernetes, workload misconfig, admission controller |
| | CIEM | Effective permissions, cross-account trust, privilege escalation, unused access |
| | Vulnerability mgmt | Agentless OS/library CVE scanning of VMs, containers, registries, serverless |
| | DSPM | Classify sensitive data in buckets and databases; data-exposure paths |
| | Security Graph | Attack paths, toxic combinations, Issues prioritization |
| | ASM / exposure | External scanning of what's actually reachable from the internet |
| **Wiz Code** | IaC, SCA, SAST, secrets | Terraform/K8s/Helm/CloudFormation, dependencies, code, secrets in repos |
| | SCM/CI posture | Branch protection, workflow risks, code-to-cloud ownership |
| **Wiz Defend** | CDR | Threat detection over cloud audit logs, correlated with graph context |
| **Wiz Sensor** | CWPP runtime | eBPF runtime detection and response on hosts/nodes |
| **AI-SPM / AI-APP** | AI posture | Inventory of models, AI services and agents; AI misconfig; AI SAST, guardrails, gateway (some in preview) |
| **Wiz Go** | Bundle | Packaging for smaller organizations |

## 4. Can free tools replace it?

**Short answer:** for a **small estate (a few AWS accounts and EKS clusters)**, free tools
cover about **80-90% of the detection value**. What they don't give you is the **correlation,
prioritization and polish**, and the part they can't really match is agentless snapshot scanning of
large VM fleets.

### Coverage by area

| Wiz area | Best free substitute(s) | Coverage | Gap |
|---|---|---|---|
| CSPM + compliance | **Prowler**, Steampipe/Powerpipe, Cloud Custodian | High | Fewer frameworks; you own the scheduling and the UI (Prowler App helps) |
| KSPM | **Kubescape**, **Trivy Operator**, Polaris, kube-linter, hardeneks | High | None material for one cluster |
| Admission control | Built-in **ValidatingAdmissionPolicy**, Kyverno, Gatekeeper | High | Policies are yours to write (libraries exist) |
| CIEM (AWS) | **Cloudsplaining**, **IAM Access Analyzer** (free tier), CloudFox, PMapper | Medium-high | No continuous "unused permission" view unless you pay for Access Analyzer unused-access or script CloudTracker |
| CIEM (K8s RBAC) | rbac-tool, KubeHound, Trivy Operator RbacAssessmentReports | Medium-high | Tools are slower-moving |
| Vulnerability mgmt (containers) | **Trivy / Trivy Operator**, Grype, OSV-Scanner, Dependency-Track | High | Prioritization (reachability, exposure) is manual |
| Vulnerability mgmt (VM snapshots) | None maintained (OpenClarity archived May 2026) | **Low** | The real Wiz moat. Matters less on immutable, provider-patched nodes (e.g. Bottlerocket, EKS Auto Mode) |
| Security Graph / attack paths | **Cartography** (Neo4j), **KubeHound**, Fix Inventory | Medium | You write the Cypher queries; nothing builds "Issues" for you |
| DSPM | Prowler S3/RDS checks + Access Analyzer + Presidio; **Macie** (paid) | **Low-medium** | No OSS data classifier for cloud stores |
| ASM | **Nuclei** + subfinder/httpx, ZAP, Amass | Medium-high | You maintain the target list |
| Wiz Code: IaC | **Checkov**, Trivy config, KICS, tflint, Conftest | High | No automatic code-to-cloud ownership mapping |
| Wiz Code: secrets | **Gitleaks**, TruffleHog (verifies live keys) | High | None material |
| Wiz Code: SCA/SAST | OSV-Scanner, Trivy, Semgrep CE / Opengrep | Medium-high | Cross-file dataflow is in paid Semgrep |
| Wiz Code: CI/SCM posture | **zizmor**, actionlint, OpenSSF Scorecard | High | None material for GitHub |
| Wiz Sensor (runtime) | **Falco**, Tetragon, Kubescape node-agent, Tracee, KubeArmor | High | Runtime alerts lack cloud context unless you add it |
| Wiz Defend (CDR) | **GuardDuty** (cheap, managed), Falco CloudTrail plugin, Sigma, Wazuh | Medium-high | GuardDuty isn't free, but is far cheaper than any CNAPP |
| Issues / workflow | **DefectDojo**, Prowler App, Dependency-Track | Medium | Dedup works; risk correlation across tools doesn't |
| AI-SPM | garak, promptfoo (testing only) | **Low** | No OSS AI-asset inventory |

### What you're really giving up
1. **One pane of glass.** Running 6-10 tools means 6-10 report formats. DefectDojo can normalize them;
   it can't correlate them.
2. **Prioritization.** Wiz's value is telling you which 5 of 5,000 findings matter. With OSS that
   judgement is yours: write a short list of Cartography/KubeHound queries for your own toxic
   combinations (e.g. "internet-exposed workload + critical CVE + role that can read a sensitive bucket").
3. **Ownership routing.** Code-to-cloud mapping, i.e. "this bucket came from line 42 of this
   Terraform file, owned by team X". Tagging (e.g. `yor` from Bridgecrew) partly closes this.
4. **Maintenance.** Each tool needs upgrades, credentials and alert routing. Budget roughly
   half a day a month per in-cluster component.

### When buying a CNAPP makes sense
- Many accounts or clouds, a large VM fleet, or customer/auditor demands for a named CSPM vendor.
- No headcount to own the tooling.
- If budget is the issue, try the cheap middle tier first: **Security Hub + GuardDuty + Inspector +
  Access Analyzer**. That's AWS-native, pay-per-use, and usually tens to low hundreds of dollars a
  month for a single account.

## 5. Free resources published by Wiz

| Resource | What | Use |
|---|---|---|
| [cloudvulndb.org](https://www.cloudvulndb.org) ([repo](https://github.com/wiz-sec/open-cvdb)) | Open DB of cloud-provider vulnerabilities that have no CVE | Track provider-side issues affecting AWS/EKS |
| [PEACH framework](https://peach.wiz.io) ([intro](https://www.wiz.io/blog/introducing-peach-a-tenant-isolation-framework-for-cloud-applications), [Kubernetes guidance](https://peach.wiz.io/kubernetes)) | Tenant-isolation framework for multi-tenant cloud apps (Privilege, Encryption, Authentication, Connectivity, Hygiene) | **Directly relevant to a multi-tenant SaaS on shared EKS.** Use it to review tenant boundaries |
| [NamespaceHound](https://github.com/wiz-sec-public/namespacehound) | Open-source checker for namespace-crossing risks in multi-tenant Kubernetes clusters (companion to PEACH) | Run it against tenant namespaces; last push Jan 2025 |
| [threats.wiz.io](https://threats.wiz.io) | Cloud Threat Landscape: catalog of real cloud incidents and attacker techniques | Threat modelling, detection ideas |
| [Wiz Academy](https://www.wiz.io/academy) | Free explainers on CNAPP, KSPM, tool comparisons | Onboarding (note: vendor-written) |
| [Wiz CTFs](https://wiz.io/ctf): The Big IAM Challenge, EKS Cluster Games, K8s LAN Party, Prompt Airlines | Hands-on cloud/K8s/AI security challenges | Team training. EKS Cluster Games is directly on-topic |

## Sources
- [Google completes acquisition of Wiz (PR Newswire)](https://www.prnewswire.com/news-releases/google-completes-acquisition-of-wiz-302710989.html)
- [Cleary Gottlieb: Google completes $32B acquisition of Wiz](https://www.clearygottlieb.com/news-and-insights/news-listing/google-completes-32-billion-acquisition-of-wiz)
- [Wiz on Google Cloud](https://cloud.google.com/wiz)
- [Wiz, Inc. (Wikipedia)](https://en.wikipedia.org/wiki/Wiz,_Inc.)
- [SACR: Wiz vendor profile](https://softwareanalyst.substack.com/p/wiz-uadp-vendor-profile)
- [Wiz Go bundle on AWS Marketplace](https://aws.amazon.com/marketplace/reviews/reviews-list/prodview-vbf35nay6mnuy)
- [Wiz Academy: open-source CNAPP tools](https://www.wiz.io/academy/cloud-security/open-source-cnapp-tools)
- [Wiz: Introducing PEACH](https://www.wiz.io/blog/introducing-peach-a-tenant-isolation-framework-for-cloud-applications)
- [Wiz CTF challenges](https://wiz.io/ctf)
- [Wiz Academy: top open-source Kubernetes security tools](https://www.wiz.io/academy/top-kubernetes-security-tools)
- Tool maintenance status: GitHub API (`archived`, `pushed_at`), queried 2026-12-15 (refreshed weekly by `scripts/update-status.py`)
