from typing import Dict, Any, List
from ..memory.short_term_memory import ShortTermMemory
from ..memory.long_term_memory import LongTermMemory
from ..memory.episodic_memory import EpisodicMemory
from ..memory.semantic_memory import SemanticMemory

class EngagementAgent:
    def __init__(self, stm: ShortTermMemory, ltm: LongTermMemory, epi: EpisodicMemory, sem: SemanticMemory):
        self.stm, self.ltm, self.epi, self.sem = stm, ltm, epi, sem

    def build_sequence(self, **lead: Any) -> Dict[str, Any]:
        """
        Prepare outreach sequence based on lead category.
        Accepts keyword args like lead_id, category, session_id.
        """
        cat = lead.get("category", "General Inquiry")
        seq: List[Dict[str, Any]] = []

        if cat == "Campaign Qualified":
            seq = [
                {"channel":"email", "template":"demo_invite"},
                {"channel":"sms", "template":"reminder"}
            ]
        elif cat == "Cold Lead":
            seq = [
                {"channel":"email", "template":"value_nurture"}
            ]
        else:
            seq = [
                {"channel":"email", "template":"info_pack"},
                {"channel":"social", "template":"follow_cta"}
            ]

        sid = lead.get("session_id", lead.get("lead_id","unknown"))
        self.stm.update(sid, sequence=seq)
        return {"sequence": seq}

    def execute_outreach(self, **sequence: Any) -> Dict[str, Any]:
        """
        Simulate sending outreach steps.
        Accepts keyword args like sequence=[{...}]
        """
        seq_list = sequence.get("sequence", [])
        sent = [{"status":"queued", **step} for step in seq_list]

        # Record a simple episodic success pattern
        if sent:
            self.epi.add_episode(pattern={"category":"Campaign Qualified"}, outcome={"reply_rate":0.25})

        return {"sent": sent}

    def handoff_to_opt(self, **payload: Any) -> Dict[str, Any]:
        """
        Prepare payload for Campaign Optimization Agent.
        Accepts keyword args like campaign_id, reason
        """
        ctx = {
            "reason": payload.get("reason","performance_review"),
            "campaign_id": payload.get("campaign_id")
        }
        return {"handoff": ctx, "status":"ready_for_optimization"}
