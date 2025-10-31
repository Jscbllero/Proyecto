# Simple utilities for ID generation and risk assessment
from datetime import datetime
import uuid


def now_iso() -> str:
    return datetime.utcnow().replace(microsecond=0).isoformat() + 'Z'


def gen_id(prefix: str) -> str:
    return f"{prefix}{uuid.uuid4().hex[:8]}"


def score_to_risk(score: int) -> str:
    """Convert numeric score to risk level:
    1-2: low
    3-4: moderate
    5+: high
    """
    try:
        s = int(score)
        if s <= 2:
            return 'low'
        if s <= 4:
            return 'moderate'
        return 'high'
    except:
        return 'low'
