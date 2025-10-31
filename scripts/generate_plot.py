from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
SURVEYS = ROOT / 'data' / 'surveys_sample.csv'
OUT = ROOT / 'src' / 'webapp' / 'static' / 'plots'
OUT.mkdir(parents=True, exist_ok=True)

if not SURVEYS.exists():
    print('No hay surveys_sample.csv')
    exit(0)

df = pd.read_csv(SURVEYS)
df['total_score'] = df['total_score'].astype(int)
plt.figure(figsize=(6,3))
sns.histplot(df['total_score'], bins=8, kde=False, color='steelblue')
plt.title('Distribución de puntajes')
plt.tight_layout()
path = OUT / 'scores_hist.png'
plt.savefig(path)
plt.close()
print('Saved', path)
