#"""Utilidades: generación de IDs y funciones de riesgo simples."""
from datetime import datetime
import uuid


def now_iso() -> str:
    return datetime.utcnow().replace(microsecond=0).isoformat() + 'Z'


def gen_id(prefix: str) -> str:
    return f"{prefix}{uuid.uuid4().hex[:8]}"


def score_to_risk(score: int) -> str:
    """Map a numeric score to a risk category.

    Example thresholds (change as needed):
    0-3 -> low
    4-6 -> moderate
    7+  -> high
    """
    try:
        s = int(score)
    except Exception:
        return 'low'
    if s <= 3:
        return 'low'
    if s <= 6:
        return 'moderate'
    return 'high'
