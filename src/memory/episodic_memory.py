from typing import List, Dict, Any

class EpisodicMemory:
    """Stores successful playbooks with outcomes (in-memory starter)."""
    def __init__(self):
        # Example: list of {pattern: {...}, outcome: {...}}
        self._episodes: List[Dict[str, Any]] = []

    def add_episode(self, pattern: Dict[str, Any], outcome: Dict[str, Any]):
        self._episodes.append({"pattern": pattern, "outcome": outcome})

    def best_match(self, query: Dict[str, Any]) -> Dict[str, Any] | None:
        # naive match for starter
        for e in reversed(self._episodes):
            if all(query.get(k) == v for k, v in e["pattern"].items()):
                return e
        return None
