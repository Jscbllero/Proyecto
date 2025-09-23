from flask import Flask, render_template, request, redirect, url_for, flash
from pathlib import Path
import csv
import sys

# Añadir src/scripts al path para importar lógica existente
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from storage import append_row, read_csv
from utils import gen_id, now_iso, score_to_risk

app = Flask(__name__)
app.secret_key = 'supersecretkey'

DATA_DIR = Path(__file__).resolve().parents[2] / 'data'
USERS_CSV = DATA_DIR / 'users_sample.csv'
SURVEYS_CSV = DATA_DIR / 'surveys_sample.csv'

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        row = {
            'user_id': gen_id('u'),
            'created_at': now_iso(),
            'first_name': request.form['first_name'],
            'last_name': request.form['last_name'],
            'birthdate': request.form['birthdate'],
            'gender': request.form['gender'],
            'location': request.form['location'],
            'consent': str(request.form.get('consent', True)),
            'profile_tags': request.form.get('profile_tags', ''),
        }
        append_row(USERS_CSV, row)
        flash('Usuario registrado exitosamente.')
        return redirect(url_for('home'))
    return render_template('register.html')

@app.route('/survey', methods=['GET', 'POST'])
def survey():
    users = read_csv(USERS_CSV)
    if not users:
        flash('No hay usuarios registrados.')
        return redirect(url_for('register'))
    if request.method == 'POST':
        user_id = request.form['user_id']
        q = [int(request.form['q1']), int(request.form['q2']), int(request.form['q3']), int(request.form['q4'])]
        total = sum(q)
        row = {
            'survey_id': gen_id('s'),
            'user_id': user_id,
            'timestamp': now_iso(),
            'q1': str(q[0]),
            'q2': str(q[1]),
            'q3': str(q[2]),
            'q4': str(q[3]),
            'total_score': str(total),
            'risk_flag': score_to_risk(total),
            'notes': request.form.get('notes', '')
        }
        append_row(SURVEYS_CSV, row)
        flash('Encuesta registrada exitosamente.')
        return redirect(url_for('home'))
    return render_template('survey.html', users=users)

@app.route('/dashboard')
def dashboard():
    surveys = read_csv(SURVEYS_CSV)
    # Datos para gráficas
    scores = [int(s['total_score']) for s in surveys] if surveys else []
    risks = [s['risk_flag'] for s in surveys] if surveys else []
    return render_template('dashboard.html', scores=scores, risks=risks, surveys=surveys)

@app.route('/recommendations/<risk_flag>')
def recommendations(risk_flag):
    # Ejemplo simple de recomendaciones
    resources = {
        'ALTO': ['Línea de ayuda psicológica', 'Contactar a un orientador escolar'],
        'MEDIO': ['Practicar técnicas de relajación', 'Hablar con un amigo de confianza'],
        'BAJO': ['Mantener hábitos saludables', 'Participar en actividades recreativas']
    }
    return render_template('recommendations.html', risk_flag=risk_flag, resources=resources.get(risk_flag, []))

if __name__ == '__main__':
    app.run(debug=True)
