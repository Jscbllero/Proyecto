
# """Script to simulate user registrations and store them in CSV."""
import sys
from pathlib import Path

# Añadir la raíz del proyecto al sys.path si no está
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.scripts.storage import append_row
from src.scripts.utils import gen_id, now_iso

DATA_DIR = ROOT / 'data'
USERS_CSV = DATA_DIR / 'users_sample.csv'


def simulate_register(sample_users: list[dict]):
    for u in sample_users:
        row = {
            'user_id': gen_id('u'),
            'created_at': now_iso(),
            'first_name': u.get('first_name', ''),
            'last_name': u.get('last_name', ''),
            'birthdate': u.get('birthdate', ''),
            'gender': u.get('gender', ''),
            'location': u.get('location', ''),
            'consent': str(u.get('consent', True)),
            'profile_tags': u.get('profile_tags', ''),
        }
        append_row(USERS_CSV, row)


if __name__ == '__main__':
    sample = [
        {'first_name': 'María', 'last_name': 'Pérez', 'birthdate': '2006-04-05', 'gender': 'F', 'location': 'Comuna 3', 'consent': True, 'profile_tags': 'student,vulnerable'},
        {'first_name': 'Juan', 'last_name': 'Gómez', 'birthdate': '2005-12-02', 'gender': 'M', 'location': 'Comuna 7', 'consent': True, 'profile_tags': 'athlete'}
    ]
    simulate_register(sample)
    print('Usuarios simulados y guardados en', USERS_CSV)
