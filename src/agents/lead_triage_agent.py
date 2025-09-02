from typing import Dict, Any
from ..memory.short_term_memory import ShortTermMemory
from ..memory.long_term_memory import LongTermMemory
from ..memory.episodic_memory import EpisodicMemory
from ..memory.semantic_memory import SemanticMemory

CATEGORIES = ["Campaign Qualified", "Cold Lead", "General Inquiry"]

class LeadTriageAgent:
    def __init__(self, stm: ShortTermMemory, ltm: LongTermMemory, epi: EpisodicMemory, sem: SemanticMemory):
        self.stm, self.ltm, self.epi, self.sem = stm, ltm, epi, sem

    def classify(self, **lead: Any) -> Dict[str, Any]:
        """
        Naive rule-based triage for starter. Replace with ML later.
        Accepts keyword args OR a dictionary unpacked.
        Example:
            classify(lead_id="123", score=80, intent_text="demo request")
        """
        score = float(lead.get("score", 0))
        intent = (lead.get("intent_text") or "").lower()

        if score >= 70 or "demo" in intent or "pricing" in intent:
            cat = "Campaign Qualified"
        elif score <= 30 or "unsubscribe" in intent:
            cat = "Cold Lead"
        else:
            cat = "General Inquiry"

        # Write to short-term and long-term
        sid = lead.get("session_id", lead.get("lead_id", "unknown"))
        self.stm.update(sid, triage=cat, last_lead=lead)
        self.ltm.upsert(lead.get("lead_id", "unknown"), last_category=cat)

        return {"category": cat, "confidence": 0.6 + (score/100)*0.4}
