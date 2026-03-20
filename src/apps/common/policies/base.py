from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

@dataclass
class Decision:
    allowed: bool
    reason: str = ""
    constraints: List[Dict[str, Any]] = field(default_factory=list)
    audit_required: bool = False
    audit_event_type: Optional[str] = None

    @staticmethod
    def allow(reason: str = "", constraints=None, audit_required=False, audit_event_type=None):
        return Decision(True, reason=reason, constraints=constraints or [], audit_required=audit_required, audit_event_type=audit_event_type)

    @staticmethod
    def deny(reason: str):
        return Decision(False, reason=reason)
