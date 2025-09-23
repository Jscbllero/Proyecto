
# """Script to simulate surveys for all users and evaluate risk."""
import sys
from pathlib import Path

# Añadir la raíz del proyecto al sys.path si no está
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.scripts.storage import append_row, read_csv
from src.scripts.utils import gen_id, now_iso, score_to_risk

DATA_DIR = ROOT / 'data'
SURVEYS_CSV = DATA_DIR / 'surveys_sample.csv'
USERS_CSV = DATA_DIR / 'users_sample.csv'


def simulate_survey_for_all():
    users = read_csv(USERS_CSV)
    if not users:
        print('No hay usuarios registrados. Ejecuta simulate_registration primero.')
        return
    for u in users:
        # ejemplo simple de 4 preguntas con respuestas 0-3
        q = [1, 2, 0, 1]
        total = sum(q)
        row = {
            'survey_id': gen_id('s'),
            'user_id': u['user_id'],
            'timestamp': now_iso(),
            'q1': str(q[0]),
            'q2': str(q[1]),
            'q3': str(q[2]),
            'q4': str(q[3]),
            'total_score': str(total),
            'risk_flag': score_to_risk(total),
            'notes': ''
        }
        append_row(SURVEYS_CSV, row)


if __name__ == '__main__':
    simulate_survey_for_all()
    print('Encuestas simuladas guardadas en', SURVEYS_CSV)
