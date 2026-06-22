# Search-Grounded Multi-Agent Cyber Risk Pipeline
An autonomous zero-day vulnerability parsing and enterprise infrastructure impact mitigation engine built with Google's Agent Development Kit (ADK) 2.0 and Gemini.

## Project Abstract
When a new zero-day vulnerability (CVE) breaks publicly, enterprise security response teams waste hours manually investigating web reports to map abstract CVE strings against flat infrastructure Excel sheets. 

This project solves that problem by orchestrating a deterministic **Multi-Agent Cascade Workflow**. It ingests unstructured text or raw CVE numbers, references live threat definitions via Google Search grounding, maps them against physical infrastructure asset inventories, and automatically records physical markdown incident tickets within the network workspace.

---

## Architectural Topology
The system abstracts tools into isolated worker clusters to maximize operational throughput and circumvent API runtime function conflicts.

1. **Threat Intel Agent:** Bound exclusively to the built-in `Google Search` tool layer. Isolates ambiguous CVE data and translates it to specific framework library names.
2. **Asset Auditor Agent:** Bound exclusively to the custom Python core inventory tool. Cross-checks identified libraries against active cloud environments, generates localized file alerts, and crafts engineering resolution playbooks.

---

## Installation & Execution

### 1. Replicate the Runtime Workspace
Ensure your virtual environment matches the system specifications precisely using the project ledger:
```bash
pip install -r requirements.txt