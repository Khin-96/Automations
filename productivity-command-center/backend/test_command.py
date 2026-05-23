import sys
import time
from command_center import CommandCenterEngine

def main():
    engine = CommandCenterEngine()
    print("======================================================================")
    print("UNIFIED AI PRODUCTIVITY COMMAND CENTER - RUNTIME GRAPH")
    print("======================================================================")
    print("Press Enter to kickoff the Weekly Executive Summary LangGraph chain.")
    input()
    
    print("Executing state graph transitions...")
    
    def log_node_transition(node_name, current_state):
        print(f"\n[Transition Trigger] Entering Node: {node_name.upper()}")
        if current_state["logs"]:
            print(f"  Latest Log: {current_state['logs'][-1]}")
        time.sleep(1.0) # Simulate execution latency
        
    final_state = engine.run_weekly_briefing(log_node_transition)
    
    print("\n" + "-" * 70)
    print("LANGGRAPH WORKFLOW CHAIN COMPLETE")
    print("-" * 70)
    
    print("\n[Notion Synchronization Output]:")
    print(final_state["notion_output"])
    
    print("\n[Gmail Communications Output Draft]:")
    print("-" * 60)
    print(final_state["gmail_output"])
    print("-" * 60)
    
    print("\n[Execution Log History]:")
    for log in final_state["logs"]:
        print(f"  {log}")
    print("======================================================================")

if __name__ == "__main__":
    main()
