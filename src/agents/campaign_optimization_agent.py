from typing import Dict, Any
from ..memory.short_term_memory import ShortTermMemory
from ..memory.long_term_memory import LongTermMemory
from ..memory.episodic_memory import EpisodicMemory
from ..memory.semantic_memory import SemanticMemory

class CampaignOptimizationAgent:
    def __init__(self, stm: ShortTermMemory, ltm: LongTermMemory, epi: EpisodicMemory, sem: SemanticMemory):
        self.stm, self.ltm, self.epi, self.sem = stm, ltm, epi, sem

    def optimize(self, metrics: Dict[str, Any]) -> Dict[str, Any]:
        """Tiny heuristic: if CTR < 1%, switch variant; if CPA too high, reduce bid."""
        ctr = float(metrics.get("ctr", 0))
        cpa = float(metrics.get("cpa", 0))
        action = []
        if ctr < 1.0:
            action.append({"action":"switch_variant","note":"Low CTR"})
        if cpa > 50:
            action.append({"action":"lower_bid","note":"High CPA"})
        if not action:
            action.append({"action":"keep_running","note":"Within targets"})
        return {"recommendations": action}
