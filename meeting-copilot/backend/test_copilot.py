import sys
import time
from meeting_copilot import MeetingCopilot

def main():
    copilot = MeetingCopilot()
    print("======================================================================")
    print("PRODUCTION-READY AI MEETING COPILOT - TEST ENVIRONMENT")
    print("======================================================================")
    
    pii_filter_input = input("Enable PII Redaction Filter? (y/n) [y]: ").strip().lower()
    pii_filter = pii_filter_input != 'n'
    
    print("\nPress Enter to start conference line connection...")
    input()
    
    meeting_transcript = [
        ("Marcus", "Let's review the cloud infrastructure deployment and database compliance status."),
        ("Sarah Jenkins", "I completed the KMS key rotation. All database clusters are encrypted at rest using AES-256."),
        ("David Chen", "Great. I checked ECS Fargate tasks. CPU loads are stable. By the way, I verified our secure API tunnel at 555-0192 and backup key key_s3_secret."),
        ("Marcus", "Awesome. Let's create a Jira task to configure AWS CloudWatch log retention. David, can you handle that?"),
        ("David Chen", "Sure, let's tag the task under Emerging Tech. I will set the retention limit to 90 days."),
        ("Sarah Jenkins", "Perfect. We also need to audit Expensify receipts tag Home-Office-2026. The 500 USD cap rules apply."),
        ("Marcus", "Excellent. I will follow up with leadership to ensure compliance alignment.")
    ]
    
    print("Streaming live transcription line-by-line...")
    print("----------------------------------------------------------------------")
    
    for speaker, text in meeting_transcript:
        print(f"\n[Audio Sync] Processing speaker line...")
        time.sleep(1.2) # Simulate speaker pause
        
        res = copilot.process_line(speaker, text, pii_filter)
        
        print(f"  {res['speaker']}: {res['text']}")
        if res["extracted_actions"]:
            print("  *** ACTION ITEM DETECTED ***")
            for act in res["extracted_actions"]:
                print(f"    - Task: {act['task']} | Assignee: {act['assignee']}")
                
        metrics = res["metrics"]
        print(f"  [AWS Telemetry] CPU: {metrics['avg_cpu_usage']}% | Accumulative Cost: ${metrics['estimated_cost']}")
        
    print("\n" + "-" * 70)
    print("MEETING COPILOT SYNC COMPLETE")
    print("-" * 70)
    print("\n[Total Extracted Action Item Database]:")
    for idx, act in enumerate(copilot.action_items):
        print(f"  {idx+1}. [{act['assignee']}] {act['task']}")
    print("======================================================================")

if __name__ == "__main__":
    main()
