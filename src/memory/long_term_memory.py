import json, pathlib
from typing import Dict, Any

STORE = pathlib.Path(__file__).parent / "_ltm_store.json"

class LongTermMemory:
    """Durable lead preferences/history. Backed by a JSON file for the starter."""
    def __init__(self):
        if not STORE.exists():
            STORE.write_text("{}");
        self._load()

    def _load(self):
        self._db: Dict[str, Any] = json.loads(STORE.read_text())

    def _save(self):
        STORE.write_text(json.dumps(self._db, indent=2))

    def get(self, lead_id: str) -> Dict[str, Any]:
        return self._db.get(lead_id, {})

    def upsert(self, lead_id: str, **attrs):
        rec = self._db.get(lead_id, {})
        rec.update(attrs)
        self._db[lead_id] = rec
        self._save()
