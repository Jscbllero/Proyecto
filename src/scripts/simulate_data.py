"""Script to simulate user registrations and survey responses."""
import sys
from pathlib import Path
import random
from datetime import datetime, timedelta

# Add project root to sys.path
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.scripts.storage import append_row, read_csv
from src.scripts.utils import gen_id, now_iso

DATA_DIR = ROOT / 'data'
USERS_CSV = DATA_DIR / 'users_sample.csv'
SURVEYS_CSV = DATA_DIR / 'surveys_sample.csv'

def simulate_users(num_users=5):
    """Simulate user registrations."""
    names = ['María', 'Juan', 'Ana', 'Carlos', 'Laura', 'Pedro', 'Sofia', 'Diego']
    occupations = ['Estudiante', 'Profesional', 'Docente', 'Independiente']
    
    users = []
    for _ in range(num_users):
        user = {
            'user_id': gen_id('u'),
            'created_at': now_iso(),
            'name': random.choice(names),
            'age': random.randint(18, 65),
            'gender': random.choice(['M', 'F']),
            'occupation': random.choice(occupations),
            'email': f"user{random.randint(100,999)}@example.com"
        }
        append_row(USERS_CSV, user)
        users.append(user)
    return users

def simulate_surveys(users, days=30):
    """Simulate survey responses for users over a period of days."""
    base_date = datetime.now() - timedelta(days=days)
    
    for day in range(days):
        current_date = base_date + timedelta(days=day)
        
        # Some users might skip some days
        active_users = random.sample(users, random.randint(1, len(users)))
        
        for user in active_users:
            # Simulate some correlation between sleep and mood
            sleep = round(random.uniform(4, 9), 1)  # Between 4-9 hours
            base_mood = 3  # Base mood level
            
            # Sleep affects mood
            if sleep < 6:
                base_mood -= 1
            elif sleep > 7:
                base_mood += 1
                
            # Add some randomness
            mood = max(1, min(5, base_mood + random.randint(-1, 1)))
            
            # Stress often inversely correlates with mood
            base_stress = 6 - mood  # If mood is high, base stress is low
            stress = max(1, min(5, base_stress + random.randint(-1, 1)))
            
            # Exercise tends to improve mood
            exercise = random.choice(['no', 'light', 'moderate', 'intense'])
            if exercise != 'no':
                mood = min(5, mood + 1)
                stress = max(1, stress - 1)
            
            survey = {
                'survey_id': gen_id('s'),
                'user_id': user['user_id'],
                'timestamp': current_date.isoformat(),
                'mood': str(mood),
                'sleep': str(sleep),
                'stress': str(stress),
                'exercise': exercise,
                'notes': f"Registro del día {current_date.strftime('%Y-%m-%d')}"
            }
            append_row(SURVEYS_CSV, survey)

def clear_data():
    """Clear existing data files."""
    if USERS_CSV.exists():
        USERS_CSV.unlink()
    if SURVEYS_CSV.exists():
        SURVEYS_CSV.unlink()

if __name__ == '__main__':
    # Clear existing data
    clear_data()
    
    # Simulate new data
    print("Simulando registros de usuarios...")
    users = simulate_users(5)
    print(f"Creados {len(users)} usuarios")
    
    print("\nSimulando encuestas...")
    simulate_surveys(users, days=30)
    surveys = read_csv(SURVEYS_CSV)
    print(f"Creadas {len(surveys)} encuestas")
    
    print("\nDatos guardados en:")
    print(f"- Usuarios: {USERS_CSV}")
    print(f"- Encuestas: {SURVEYS_CSV}")