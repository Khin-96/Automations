import time
from typing import Dict, Any, List, Callable

class StateGraph:
    def __init__(self):
        self.nodes: Dict[str, Callable[[Dict[str, Any]], Dict[str, Any]]] = {}
        self.edges: Dict[str, str] = {}
        self.start_node: str = ""

    def add_node(self, name: str, func: Callable[[Dict[str, Any]], Dict[str, Any]]):
        self.nodes[name] = func

    def set_entry_point(self, name: str):
        self.start_node = name

    def add_edge(self, source: str, target: str):
        self.edges[source] = target

    def execute(self, initial_state: Dict[str, Any], callback: Callable[[str, Dict[str, Any]], None] = None) -> Dict[str, Any]:
        """Runs the state machine step-by-step from the entry node following registered edge paths."""
        current_node = self.start_node
        state = initial_state
        state["logs"] = state.get("logs", [])
        
        while current_node and current_node in self.nodes:
            if callback:
                callback(current_node, state)
            state = self.nodes[current_node](state)
            current_node = self.edges.get(current_node, None)
            
        return state

class CommandCenterEngine:
    def __init__(self):
        pass

    def build_briefing_graph(self) -> StateGraph:
        graph = StateGraph()
        
        # Define node functions
        def fetch_slack_logs(state: Dict[str, Any]) -> Dict[str, Any]:
            state["logs"].append("[Slack Agent] Scraping channels: #sprint-updates, #ops-alerts.")
            state["slack_data"] = [
                "Sarah Jenkins resolved the KMS key rotation security audit.",
                "David Chen is reviewing Fargate containers logging policies."
            ]
            return state

        def fetch_crm_leads(state: Dict[str, Any]) -> Dict[str, Any]:
            state["logs"].append("[HubSpot Agent] Querying active leads and ICP metrics.")
            state["crm_data"] = {
                "qualified_lead": "ApexLogistics",
                "score": 92,
                "pain": "Manual dispatch bottlenecks during route expansion."
            }
            return state

        def reasoning_brain(state: Dict[str, Any]) -> Dict[str, Any]:
            state["logs"].append("[Brain Node] LangGraph mapping dependencies and compiling tasks.")
            state["compiled_briefing"] = {
                "tasks": [
                    "Audit Home-Office-2026 Expensify submissions matching 500 USD caps.",
                    "Verify SRE temporary credentials on production DB logins."
                ],
                "lead_notes": "ApexLogistics qualified with 92% score. Outreach draft needed."
            }
            return state

        def create_notion_tasks(state: Dict[str, Any]) -> Dict[str, Any]:
            state["logs"].append("[Notion Sync] Creating action databases in workspace.")
            state["notion_output"] = "\n".join([f"- [Task] {t}" for t in state["compiled_briefing"]["tasks"]])
            return state

        def draft_gmail(state: Dict[str, Any]) -> Dict[str, Any]:
            state["logs"].append("[Gmail Agent] Drafting executive report to executive-board@corp.com.")
            lead_info = state["crm_data"]
            state["gmail_output"] = f"""To: executive-board@corp.com
Subject: Weekly Operations & Lead Briefing

Dear Leadership,

Technical Operations Update:
- KMS encryption key rotation completed by Sarah Jenkins.
- Container log retention config in-progress.

Lead pipeline activity:
- Qualified Prospect: {lead_info['qualified_lead']} (ICP Alignment: {lead_info['score']}%)
  Pain: {lead_info['pain']}

Best regards,
Operations Command Center"""
            return state

        graph.add_node("fetch_slack", fetch_slack_logs)
        graph.add_node("fetch_crm", fetch_crm_leads)
        graph.add_node("reasoning", reasoning_brain)
        graph.add_node("sync_notion", create_notion_tasks)
        graph.add_node("draft_email", draft_gmail)
        
        graph.set_entry_point("fetch_slack")
        graph.add_edge("fetch_slack", "fetch_crm")
        graph.add_edge("fetch_crm", "reasoning")
        graph.add_edge("reasoning", "sync_notion")
        graph.add_edge("sync_notion", "draft_email")
        
        return graph

    def run_weekly_briefing(self, callback: Callable[[str, Dict[str, Any]], None] = None) -> Dict[str, Any]:
        graph = self.build_briefing_graph()
        initial_state = {"logs": []}
        return graph.execute(initial_state, callback)
