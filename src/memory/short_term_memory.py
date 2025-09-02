from collections import defaultdict
from typing import Dict, Any, List

class ShortTermMemory:
    """Ephemeral context per conversation/session."""
    def __init__(self):
        self._ctx: Dict[str, Dict[str, Any]] = defaultdict(dict)

    def get(self, session_id: str) -> Dict[str, Any]:
        return self._ctx[session_id]

    def update(self, session_id: str, **kwargs):
        self._ctx[session_id].update(kwargs)

    def clear(self, session_id: str):
        self._ctx.pop(session_id, None)
