import re
from typing import Dict, Any

class SupportEngine:
    def __init__(self):
        # Local mock knowledge base
        self.kb = {
            "billing": [
                "To dispute incorrect charges, we require the billing invoice date and transaction ID.",
                "Refund processing takes 3-5 business days depending on banking operators.",
                "Account cancellations must be requested 24 hours prior to the billing renewal cycle."
            ],
            "technical": [
                "API requests return 504 codes if database proxies encounter active connection timeouts.",
                "Container logging is handled via AWS CloudWatch logs with adjustable retention thresholds.",
                "Database credentials rotate automatically; direct production queries require IAM tokens."
            ],
            "sales": [
                "Custom SLA upgrades are managed on the Enterprise pricing tier.",
                "Enterprise accounts are assigned a dedicated Growth Representative and technical success SRE.",
                "Annual commitments are eligible for up to 20% discount on runtime compute resources."
            ]
        }

    def clean_tokens(self, text: str) -> list:
        """Tokenizes and normalizes text string."""
        return re.findall(r"\b\w{3,}\b", text.lower())

    def analyze_sentiment(self, text: str, user_mood: str = "neutral") -> float:
        """Calculates a simulated sentiment score between 0.0 (negative) and 1.0 (positive)."""
        tokens = self.clean_tokens(text)
        
        # Word lists
        negative_words = ["cancel", "dispute", "charge", "fail", "timeout", "error", "down", "wrong", "broke"]
        positive_words = ["love", "upgrade", "pricing", "interest", "help", "thanks", "great", "resolved"]
        
        neg_count = sum(1 for t in tokens if t in negative_words)
        pos_count = sum(1 for t in tokens if t in positive_words)
        
        score = 0.5 # baseline
        if pos_count > neg_count:
            score += 0.2
        elif neg_count > pos_count:
            score -= 0.25
            
        # Apply emulated user mood modifier
        if user_mood == "angry":
            score = max(0.05, score - 0.2)
        elif user_mood == "happy":
            score = min(0.98, score + 0.15)
            
        return round(score, 2)

    def classify_ticket(self, text: str) -> Dict[str, str]:
        """Categorizes tickets and determines urgency priority score."""
        tokens = self.clean_tokens(text)
        text_lower = text.lower()
        
        # Classification keywords
        billing_keywords = ["bill", "charge", "refund", "invoice", "pay", "credit", "license"]
        tech_keywords = ["api", "database", "fargate", "cloudwatch", "error", "timeout", "cluster", "connection"]
        
        is_billing = any(k in tokens or k in text_lower for k in billing_keywords)
        is_tech = any(k in tokens or k in text_lower for k in tech_keywords)
        
        category = "general"
        if is_tech:
            category = "technical"
        elif is_billing:
            category = "billing"
        else:
            category = "sales"
            
        # Priority rules
        priority = "Medium"
        if category == "technical" and any(w in text_lower for w in ["timeout", "down", "error", "outage"]):
            priority = "High"
        elif category == "billing" and "dispute" in text_lower:
            priority = "High"
        elif category == "sales":
            priority = "Low"
            
        return {
            "category": category,
            "priority": priority
        }

    def route_ticket(self, category: str, priority: str) -> str:
        """Determines target escalation route queue."""
        if category == "technical" and priority == "High":
            return "Infrastructure SRE Alert Queue"
        elif category == "billing" and priority == "High":
            return "VIP Billing Escalation Queue"
        elif category == "billing":
            return "Billing Operations Queue"
        elif category == "sales":
            return "Growth Sales Queue"
        else:
            return "Tier-1 Support Queue"

    def auto_draft_reply(self, category: str, sentiment: float, text: str) -> str:
        """Compiles a context-aware answer draft using local knowledge base guidelines."""
        sentences = []
        
        if category == "billing":
            sentences.append("Thank you for contacting Billing Operations. We have received your query regarding account charges.")
            if sentiment < 0.3:
                sentences.append(f"We apologize for the billing issue. Guidelines dictate: '{self.kb['billing'][1]}'")
            else:
                sentences.append(f"Regarding account adjustments: '{self.kb['billing'][0]}'")
            sentences.append("A billing specialist is reviewing the account log history to confirm credit adjustments.")
            
        elif category == "technical":
            sentences.append("Thank you for contacting systems engineering. Our technical teams have received your connection log alerts.")
            sentences.append(f"System architecture note: '{self.kb['technical'][0]}'")
            if "database" in text.lower():
                sentences.append(f"Access details: '{self.kb['technical'][2]}'")
            sentences.append("SRE nodes are monitoring database latencies. We will update you as diagnostics run.")
            
        else: # sales / general
            sentences.append("Thank you for your interest in our scalable corporate solutions.")
            sentences.append(f"Enterprise parameters: '{self.kb['sales'][0]}'")
            sentences.append(f"Billing details: '{self.kb['sales'][2]}'")
            sentences.append("Our account operations lead will contact you to establish custom SLA goals.")
            
        return " ".join(sentences)

    def process_ticket(self, text: str, user_mood: str = "neutral") -> Dict[str, Any]:
        """Runs the complete automation loop on an incoming ticket."""
        sentiment = self.analyze_sentiment(text, user_mood)
        classification = self.classify_ticket(text)
        route = self.route_ticket(classification["category"], classification["priority"])
        reply_draft = self.auto_draft_reply(classification["category"], sentiment, text)
        
        return {
            "ticket_text": text,
            "sentiment_score": sentiment,
            "category": classification["category"],
            "priority": classification["priority"],
            "target_route": route,
            "reply_draft": reply_draft
        }
