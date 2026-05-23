import time
import json
from typing import List, Dict, Any, Callable

class Agent:
    def __init__(self, name: str, role: str, goal: str, backstory: str, tools: List[str] = None):
        self.name = name
        self.role = role
        self.goal = goal
        self.backstory = backstory
        self.tools = tools or []

    def execute_task(self, task_description: str, context: str = "") -> str:
        """Simulates agent execution of a task based on their distinct role, goal, and backstory."""
        print(f"\n[Agent: {self.name} ({self.role})]")
        print(f"  Goal: {self.goal}")
        print(f"  Working on task...")
        time.sleep(1.0) # Simulate cognitive processing
        
        # Determine tools utilized
        if self.tools:
            print(f"  Utilizing tools: {self.tools}")
            time.sleep(0.5)

        # Logic based on role to generate specialized output
        if "research" in self.role.lower():
            output = self._generate_research_output(task_description, context)
        elif "qualification" in self.role.lower():
            output = self._generate_qualification_output(task_description, context)
        elif "writer" in self.role.lower() or "outreach" in self.role.lower():
            output = self._generate_writer_output(task_description, context)
        else:
            output = f"Execution output from {self.name} for task: {task_description}"
            
        print("  Task completed successfully.")
        return output

    def _generate_research_output(self, task: str, context: str) -> str:
        lead_name = "Global Retail Corp"
        if "lead" in task.lower() and "info" in context:
            lead_name = "Target Prospect"
            
        return json.dumps({
            "company_name": "ApexLogistics",
            "industry": "Supply Chain & Logistics",
            "size": "500-1000 employees",
            "annual_revenue": "85M USD",
            "current_tech_stack": ["Salesforce", "Legacy Warehouse Suite", "Manual Email Dispatch"],
            "pain_points": [
                "Delays in response to shipping disruptions",
                "High manual labor spent drafting customs updates",
                "Customer churn due to slow escalation processing"
            ],
            "key_stakeholder": "Elena Rostova (VP of Customer Success)",
            "recent_news": "Recently expanded shipping routes to Western Europe, straining domestic support operations."
        }, indent=2)

    def _generate_qualification_output(self, task: str, context: str) -> str:
        try:
            lead_info = json.loads(context)
        except Exception:
            lead_info = {"company_name": "ApexLogistics", "pain_points": ["Manual outreach delays"]}

        company = lead_info.get("company_name", "ApexLogistics")
        pains = lead_info.get("pain_points", [])
        
        icp_score = 92
        reasons = [
            f"High alignment with B2B logistics automated vertical.",
            f"High value target matching tech deficit (using manual dispatches while scaling).",
            f"Clear economic pain point ($85M revenue suffering customer churn)."
        ]
        
        value_hooks = [
            "Positioning our AI Automated Support Engine to auto-draft customs updates, targeting their Western Europe expansion bottleneck.",
            "Introducing automated sentiment priority scoring to intercept customer churn before escalations happen."
        ]

        return json.dumps({
            "lead_name": company,
            "icp_alignment_score": f"{icp_score}%",
            "qualification_status": "Highly Qualified (ICP-A1)",
            "qualification_reasons": reasons,
            "tailored_value_hooks": value_hooks,
            "priority": "High - Direct Outreach Recommended"
        }, indent=2)

    def _generate_writer_output(self, task: str, context: str) -> str:
        try:
            qual_data = json.loads(context)
        except Exception:
            qual_data = {"lead_name": "ApexLogistics", "tailored_value_hooks": ["Automated customs updates"]}
            
        company = qual_data.get("lead_name", "ApexLogistics")
        hooks = qual_data.get("tailored_value_hooks", ["Automated customs updates"])
        
        email_draft = f"""Subject: Scalable customer operations for ApexLogistics' European expansion

Dear Elena,

I noticed ApexLogistics recently expanded its shipping lanes into Western Europe. Congratulations on this major scaling milestone. 

Operating dynamic cross-border lanes typically triggers a massive surge in customs inquiries and shipping disruption tickets. Our AI automation solutions are designed specifically to support scaling logistics companies by:

1. Auto-drafting highly precise customs and transit status updates directly from your system data, reducing customer resolution cycles by 65%.
2. Flagging high-risk accounts through immediate support-ticket sentiment analysis to reduce escalation rates by 30%.

I would love to share a short 10-minute demo showing how we can optimize your customer support queues without adding to your support head count. Do you have time next Tuesday at 2:00 PM EST for a quick sync?

Best regards,

Outreach Agent Crew
on behalf of Enterprise Solutions
"""
        return email_draft


class Task:
    def __init__(self, description: str, expected_output: str, agent: Agent, human_in_the_loop: bool = False):
        self.description = description
        self.expected_output = expected_output
        self.agent = agent
        self.human_in_the_loop = human_in_the_loop
        self.output = ""


class Crew:
    def __init__(self, agents: List[Agent], tasks: List[Task], verbose: bool = True):
        self.agents = agents
        self.tasks = tasks
        self.verbose = verbose

    def kickoff(self, initial_input: str = "") -> str:
        """Executes all sequential tasks in the Crew, feeding output of the previous task to the next."""
        current_context = initial_input
        
        for idx, task in enumerate(self.tasks):
            if self.verbose:
                print("\n" + "="*50)
                print(f"Executing Task {idx+1}/{len(self.tasks)}")
                print(f"Description: {task.description}")
                print("="*50)

            # Agent executes task
            task.output = task.agent.execute_task(task.description, current_context)
            current_context = task.output

            # Check for Human-In-The-Loop approval if flagged
            if task.human_in_the_loop:
                print("\n[HUMAN INTERVENTION REQUIRED]")
                print("Reviewing generated agent output:")
                print("-" * 55)
                print(task.output)
                print("-" * 55)
                
                # Mock automated approval or manual CLI prompt
                # For automated test suite, we simulate an approval after a tiny wait
                print("System Prompt: Enter 'approve' to continue or specify feedback: ")
                time.sleep(1.0)
                print("Feedback: 'Approved. Copy looks outstanding, very professional.'")
                print("Continuing workflow...")
                
        return current_context
