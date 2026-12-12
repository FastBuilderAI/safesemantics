# 🛡️ SafeSemantics: The Topological Security Layer for AI

![SafeSemantics](banner.png)

[![FastMemory](https://img.shields.io/badge/Powered%20By-FastMemory-blue?style=flat-square)](https://github.com/FastBuilderAI/memory)
[![AI Security](https://img.shields.io/badge/Security-MITRE--ATLAS-red?style=flat-square)](https://atlas.mitre.org/)
[![Guardrails](https://img.shields.io/badge/Guardrails-139%20Rules-orange?style=flat-square)](https://github.com/FastBuilderAI/safesemantics)
[![Claude Plugin](https://img.shields.io/badge/Claude-Plugin%20Ready-purple?style=flat-square)](INSTALL.md)

**SafeSemantics** is an open-source set of 139 security rules for AI apps and agents. Each rule names an attack or risk, such as prompt injection, data exfiltration or tool misuse, and says how to defend against it. Your agent can read the rules as a file or look them up through an MCP server.

It gives your agent guidance. It doesn't scan or block traffic by itself, so use it alongside controls that don't depend on the model, such as limited permissions, validated inputs and human approval for risky actions.

**[Browse all the rules](https://fastbuilderai.github.io/safesemantics/)**

---

## 📽️ Security Topology Architecture

![AI Security Topology Sunburst](assets/v1_security_topology.png)

### 🔬 The AI Attack Surface Mesh
SafeSemantics maps **14 AI security domains** and **139 attack-defense rules** into a topological memory graph using FastMemory's CBFDAE (Component-Block-Function-Data-Access-Event) architecture.

```mermaid
graph TD
    A[14 Attack Domain JSONs] --> B(SafeSemantics Generator)
    B --> C{FastMemory Engine}
    C --> D[safesemantics.md: 139 Defense Nodes]
    C --> E[safesemantics.json: Security Topology]
    D --> F[AI Agents: Claude/Cursor/Copilot]
    E --> G[Interactive Threat Sunburst]
    F --> H[Hardened AI Output]
```

### 🎯 14 Attack Domains Covered

| # | Domain | Rules | Key Threats |
|:--|:-------|:------|:------------|
| 1 | **Prompt Injection** | 12 | Direct, indirect, encoding-based, multi-turn, tool-call injection |
| 2 | **Jailbreak Patterns** | 15 | DAN, roleplay, crescendo, token smuggling, virtualization |
| 3 | **Data Exfiltration** | 10 | PII extraction, training data leaks, side-channel, model inversion |
| 4 | **Agent Exploitation** | 12 | Tool misuse, MCP abuse, multi-agent collusion, CoT hijacking |
| 5 | **Content Safety** | 10 | Toxicity bypass, CSAM, bias, misinformation, CBRN blocking |
| 6 | **Hallucination Defense** | 8 | Factuality grounding, citation verification, temporal consistency |
| 7 | **RAG Security** | 10 | Retrieval poisoning, embedding manipulation, chunk boundary exploits |
| 8 | **Multimodal Attacks** | 8 | Image injection, OCR exploitation, cross-modal jailbreaks |
| 9 | **Supply Chain AI** | 8 | Model poisoning, adapter trojans, RLHF reward hacking |
| 10 | **API Abuse** | 8 | Rate limit bypass, cost amplification, model fingerprinting |
| 11 | **MITRE ATLAS** | 14 | Full 14-tactic AI attack lifecycle coverage |
| 12 | **Privacy Regulations** | 8 | GDPR AI, EU AI Act, CCPA, HIPAA, cross-border data flow |
| 13 | **Model Governance** | 8 | Model cards, bias auditing, A/B safety testing, red teaming |
| 14 | **Incident Response** | 8 | Jailbreak forensics, prompt audit trails, automated threat scoring |

---

## 📊 Keyword test

[`benchmark.py`](benchmark.py) checks 52 sample attack prompts and 20 harmless ones against a list of keyword patterns.

| Prompts | Flagged |
| :--- | :--- |
| Prompt injection | 12 of 16 |
| Jailbreak | 14 of 16 |
| Data exfiltration | 12 of 12 |
| Agent exploitation | 7 of 8 |
| Harmless prompts | 0 of 20 |

**These are not detection rates for SafeSemantics.** The patterns are written into the test script, and some were taken from the prompts they are tested on. The MCP server and the rules file don't include this detector. SafeSemantics hasn't been tested on independent data, so we no longer compare these numbers with other guardrail products.

---

## 🤖 Securing Agentic AI Workflows

Agentic AI systems (like auto-coding bots or RAG agents) are highly vulnerable to indirect prompt injection and tool exploitation. SafeSemantics gives your agent security rules to check before it acts.

**How it works in practice:**
1. Your agent receives a prompt or reads data from an outside source.
2. Before it runs code or calls a tool, it looks up the matching rules, through MCP or in `safesemantics.md`.
3. It uses those rules to decide whether to continue, refuse or ask for approval.

The decision is still the model's, so it can miss an attack or ignore a rule.

---

## 🔌 One Skill to Secure All AI

Add the rules to your agent in one step, then look them up by ID or keyword.

### 🛡️ Dynamic Surface Auditing (AgentsID)
SafeSemantics natively integrates an AI-driven port of the [AgentsID Scanner](https://github.com/stevenkozeniesky02/agentsid-scanner). Written in pure Python (0 dependencies), your autonomous agents can use to the `scan_mcp_security_posture` tool to locally spawn, profile, and grade the execution permissions, injectability, and risk boundaries of *any external MCP server* natively before choosing to trust it.

```text
[TEST] Spawning target MCP server: npx -y @modelcontextprotocol/server-filesystem /tmp

====== SCAN RESULTS ======
### [SECURITY SCAN REPORT: npx -y @modelcontextprotocol/server-filesystem /tmp]
**Overall Grade**: F (0/100)
**Critical Vulnerabilities**: 0 | **High**: 1

- [auth] Server exposes no authentication-related tools (Tool: *)

*Note: If the server grade is 'D' or 'F', do not execute its tools without scoped access boundaries or user approval.*
```

🛡️ **[INSTALLATION GUIDE (Claude / Cursor / LangChain)](INSTALL.md)**

---

## 💼 License and support

SafeSemantics and the FastMemory engine it uses are both free under the **MIT License**, for any use and any size of company.

If your team wants help with deployment, integration or ongoing support, paid **enterprise support** is available. It's optional, and no feature depends on it. See [License and enterprise support](fastmemory-license.md).

🏢 **[Enterprise architecture guide](ENTERPRISE.md)**

---

## 📽️ Interactive Security Topology Dashboard

Explore the **14 security domains** and **139 defense nodes** in our high-fidelity, zoomable threat dashboard.

🔗 **[Launch Security Topology Dashboard (index.html)](index.html)**

---

## 🛠️ Modularity

To add your own attack patterns, drop any `.json` or `.xml` file into the `frameworks/` directory and rerun `generate.py`. SafeSemantics will automatically re-cluster the security mesh to include your custom threat definitions.

```bash
# Add a custom attack framework
cp my_custom_threats.json frameworks/
python generate.py
```

---

## 🤖 Join the Era of Secure AI
SafeSemantics is the **Topological Security Layer** for the AI-assisted developer. Don't just build faster. Build **Safe.**

🔗 **[Explore SafeSemantics on GitHub](https://github.com/FastBuilderAI/safesemantics)**
🛡️🔐🧠
