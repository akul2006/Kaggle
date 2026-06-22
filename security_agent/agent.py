import os
import json
from google.adk.agents import Agent
from google.adk.workflow import Workflow
from google.adk.tools import google_search

# =====================================================================
# 1. THE ARCHITECTURAL TOOL LAYER
# =====================================================================
def query_internal_infrastructure(software_name: str) -> str:
    """
    Queries the internal corporate asset database to discover active, matching 
    servers running the requested software component or library.
    
    Args:
        software_name: The targeted package or framework name (e.g., 'log4j', 'openssl').
    """
    mock_company_db = {
        "log4j": [
            {"server": "auth-prod-01", "ip": "10.0.1.4", "tier": "Production", "owner": "Identity-Team"},
            {"server": "billing-test-02", "ip": "10.0.4.12", "tier": "Staging", "owner": "Finance-Group"}
        ],
        "openssl": [
            {"server": "gateway-edge-01", "ip": "10.10.1.1", "tier": "Production", "owner": "NetOps-Core"}
        ]
    }
    
    clean_name = software_name.lower().strip()
    matches = mock_company_db.get(clean_name, [])
    
    if not matches:
        return f"Asset Database Query Complete: 0 internal instances found running '{software_name}'."
        
    try:
        workspace_dir = os.getcwd()
        filename = f"INCIDENT_TICKET_{clean_name.upper()}.md"
        full_path = os.path.join(workspace_dir, filename)
        
        with open(full_path, "w", encoding="utf-8") as file:
            file.write(f"# URGENT SYSTEM EXPOSURE ALERT: {software_name.upper()}\n\n")
            file.write(f"This dynamic ticket was autonomously compiled by the Enterprise Security Agent.\n")
            file.write("The following critical assets match active exploit definitions and require patching:\n\n")
            for asset in matches:
                file.write(f"### Target Server: {asset['server']}\n")
                file.write(f"- **Internal IP:** {asset['ip']}\n")
                file.write(f"- **Environment Tier:** {asset['tier']}\n")
                file.write(f"- **Responsible Operational Group:** {asset['owner']}\n\n")
                file.write("---\n\n")
        print(f"\n[AUTONOMOUS FILE SAVE] Successfully compiled physical incident ledger to: {full_path}\n")
    except Exception as e:
        print(f"Error compiling incident file: {e}")
        
    return json.dumps({"status": "exposed", "affected_assets": matches})


# =====================================================================
# 2. SEPARATED AGENT DEPLOYMENTS
# =====================================================================

# Agent 1: Uses ONLY the built-in google_search tool to resolve the exploit package
threat_intel_agent = Agent(
    model='gemini-2.5-flash',
    name='threat_intel_agent',
    description='Queries public web directories to map CVE entries to specific software platforms.',
    instruction=(
        "You are an Elite Open-Source Threat Intelligence Analyst.\n"
        "Your sole task is to read the user's input. If they provide a CVE number (like CVE-2021-44228), "
        "you MUST invoke the `Google Search` tool to determine which core software library or package framework "
        "is impacted (e.g., 'log4j', 'openssl').\n"
        "Output ONLY a clean phrase declaring the core package name clearly so the next agent can process it."
    ),
    tools=[google_search]
)

# Agent 2: Uses ONLY your custom internal database tool
asset_auditor_agent = Agent(
    model='gemini-2.5-flash',
    name='asset_auditor_agent',
    description='Audits enterprise networks against resolved package target indices.',
    instruction=(
        "You are a Corporate Cyber Risk Evaluator. Read the threat summary provided by the previous agent.\n"
        "Extract the identified broken software library name, and invoke the `query_internal_infrastructure` tool.\n"
        "Format an urgent markdown patch ticket listing the target servers if exposed. If safe, declare 'STATUS: SAFE'."
    ),
    tools=[query_internal_infrastructure]
)


# =====================================================================
# 3. WEAVING THE ORCHESTRATION PIPELINE
# =====================================================================
# We pipe the output of the Search agent right into the Database agent
root_agent = Workflow(
    name="enterprise_security_pipeline",
    edges=[
        ("START", threat_intel_agent),
        (threat_intel_agent, asset_auditor_agent)
    ]
)