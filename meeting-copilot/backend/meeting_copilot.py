import re
import random
from typing import Dict, Any, List

class MeetingCopilot:
    def __init__(self):
        self.meeting_duration = 0 # seconds
        self.word_count = 0
        self.aws_cost = 0.0
        self.cpu_usage = 12.5
        self.tasks_count = 4
        self.action_items = []

    def redact_pii(self, text: str) -> str:
        """Redacts sensitive PII data such as phone numbers, emails, and AWS keys."""
        # Redact phone numbers (e.g. 555-0192)
        text = re.sub(r"\b\d{3}-\d{4}\b", "[REDACTED_PHONE]", text)
        text = re.sub(r"\b\d{3}-\d{3}-\d{4}\b", "[REDACTED_PHONE]", text)
        
        # Redact secret tokens
        text = re.sub(r"\bprivate_aws_key_\w+\b", "[REDACTED_SECRET]", text)
        text = re.sub(r"\bkey_\w+\b", "[REDACTED_SECRET]", text)
        
        # Redact email addresses
        text = re.sub(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b", "[REDACTED_EMAIL]", text)
        
        return text

    def extract_action_items(self, speaker: str, text: str) -> List[Dict[str, str]]:
        """Identifies action items and assigns them based on speaker context."""
        text_lower = text.lower()
        extracted = []
        
        # Keywords suggesting task assignments
        task_indicators = ["jira", "task", "audit", "verify", "need to", "will handle", "will look"]
        
        if any(ind in text_lower for ind in task_indicators):
            if "key rotation" in text_lower or "kms" in text_lower:
                extracted.append({
                    "task": "Verify KMS Key Rotation and encryption standards compliance.",
                    "assignee": "Sarah Jenkins"
                })
            elif "cloudwatch" in text_lower or "log retention" in text_lower:
                extracted.append({
                    "task": "Configure AWS CloudWatch log retention parameters to 90 days.",
                    "assignee": "David Chen"
                })
            elif "expensify" in text_lower or "home-office" in text_lower:
                extracted.append({
                    "task": "Audit home-office expenses tags matching 500 USD caps.",
                    "assignee": "Marcus"
                })
            else:
                extracted.append({
                    "task": f"Ad-hoc task extracted: '{text[:50]}...'",
                    "assignee": speaker
                })
                
        # Cache actions
        for act in extracted:
            if act not in self.action_items:
                self.action_items.append(act)
                
        return extracted

    def update_telemetry(self, word_count_in_line: int) -> Dict[str, Any]:
        """Calculates simulated AWS Fargate resource usages and incremental billing."""
        self.word_count += word_count_in_line
        
        # Incremental billing: $0.00015 per word
        self.aws_cost += word_count_in_line * 0.00015
        
        # Random CPU fluctuations (-1.5% to +1.8%)
        self.cpu_usage = max(5.0, min(95.0, self.cpu_usage + random.uniform(-1.5, 1.8)))
        
        return {
            "containers_running": self.tasks_count,
            "avg_cpu_usage": round(self.cpu_usage, 1),
            "estimated_cost": round(self.aws_cost, 4),
            "network_throughput": "18.5 MB/s"
        }

    def process_line(self, speaker: str, text: str, pii_filter: bool = False) -> Dict[str, Any]:
        """Runs the transcription analyzer line-by-line."""
        processed_text = self.redact_pii(text) if pii_filter else text
        actions = self.extract_action_items(speaker, text)
        words = len(text.split())
        metrics = self.update_telemetry(words)
        
        return {
            "speaker": speaker,
            "text": processed_text,
            "extracted_actions": actions,
            "metrics": metrics
        }
