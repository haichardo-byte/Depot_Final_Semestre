from dataclasses import dataclass
from datetime import datetime

@dataclass
class Event:
    event_id: str
    matricule: str
    etablissement: str
    event_type: str  # entry / exit
    event_time: float

    @classmethod
    def from_dict(cls, d: dict) -> "Event":
        return cls(
            event_id=d["event_id"],
            matricule=d["matricule"],
            etablissement=d["etablissement"],
            event_type=d["event_type"],
            event_time=datetime.fromisoformat(d["event_time"]).timestamp(),
        )