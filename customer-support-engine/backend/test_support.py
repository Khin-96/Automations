import sys
from support_engine import SupportEngine

def main():
    engine = SupportEngine()
    print("======================================================================")
    print("AI CUSTOMER SUPPORT AUTOMATION ENGINE - TEST ENVIRONMENT")
    print("======================================================================")
    print("Ready to process incoming customer support requests. Type 'exit' to quit.")
    print("----------------------------------------------------------------------")
    
    sample_tickets = [
        ("Charged for 2 extra licenses I cancelled last month", "angry"),
        ("API returns 504 Gateway Timeout when connecting to production cluster", "neutral"),
        ("Looking to upgrade our current tier to Enterprise custom SLA", "happy")
    ]
    
    print("Sample Support Tickets to Try:")
    for idx, (t, mood) in enumerate(sample_tickets):
        print(f" [{idx + 1}] \"{t}\" (Emulated Mood: {mood})")
    print("----------------------------------------------------------------------")

    while True:
        try:
            query = input("\nEnter support ticket text (or type number 1-3 for sample): ").strip()
            if not query:
                continue
                
            if query.lower() in ["exit", "quit", "q"]:
                print("Closing Support Engine Test Environment.")
                break
                
            mood = "neutral"
            if query in ["1", "2", "3"]:
                idx = int(query) - 1
                query, mood = sample_tickets[idx]
                print(f"Selected: \"{query}\" (Mood: {mood})")
            else:
                user_mood_input = input("Select emulated mood (angry/neutral/happy) [neutral]: ").strip().lower()
                if user_mood_input in ["angry", "neutral", "happy"]:
                    mood = user_mood_input

            print("\nProcessing Support Ticket automation sequence...")
            res = engine.process_ticket(query, mood)
            
            print("\n[Step 1] Sentiment Scoring:")
            print(f"  Calculated Sentiment: {res['sentiment_score']} (Mood: {mood})")
            
            print("\n[Step 2] Category & Urgency Classification:")
            print(f"  Category: {res['category'].upper()}")
            print(f"  Priority Level: {res['priority'].upper()}")
            
            print("\n[Step 3] Smart Operations Routing:")
            print(f"  Escalation Target: {res['target_route']}")
            
            print("\n[Step 4] Auto-Drafted Agent Response:")
            print("-" * 70)
            print(res['reply_draft'])
            print("-" * 70)
            print("======================================================================")
            
        except KeyboardInterrupt:
            print("\nClosing Support Engine Test Environment.")
            break
        except Exception as e:
            print(f"An unexpected error occurred during execution: {str(e)}")

if __name__ == "__main__":
    main()
