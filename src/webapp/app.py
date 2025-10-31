import os
import sys
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, flash
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
import io
import base64

# Add src/scripts to path to import existing logic
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from storage import append_row, read_csv
from utils import gen_id, now_iso, score_to_risk

app = Flask(__name__)
app.secret_key = 'supersecretkey'

def create_bar_plot(data, title):
    """Create a bar plot and return it as a base64 encoded string"""
    plt.figure(figsize=(8, 4))
    plt.clf()
    sns.set_style("whitegrid")
    
    # Create the bar plot
    if isinstance(data, list):
        data = np.array(data)
    
    counts = np.bincount(data)
    plt.bar(range(len(counts)), counts)
    plt.title(title)
    plt.xlabel('Valor')
    plt.ylabel('Frecuencia')
    
    # Save plot to bytes buffer
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=100, bbox_inches='tight', 
                facecolor='white', edgecolor='none')
    plt.close()
    
    # Encode to base64
    buf.seek(0)
    plot_url = base64.b64encode(buf.getvalue()).decode('utf-8')
    return f'data:image/png;base64,{plot_url}'

def create_pie_plot(data, labels, title):
    """Create a pie chart and return it as a base64 encoded string"""
    plt.figure(figsize=(6, 4))
    plt.clf()
    
    # Create pie chart
    plt.pie(data, labels=labels, autopct='%1.1f%%')
    plt.title(title)
    
    # Save plot to bytes buffer
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=100, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    
    # Encode to base64
    buf.seek(0)
    plot_url = base64.b64encode(buf.getvalue()).decode('utf-8')
    return f'data:image/png;base64,{plot_url}'

DATA_DIR = Path(__file__).resolve().parents[2] / 'data'
DATA_DIR.mkdir(parents=True, exist_ok=True)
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
            'name': request.form['name'],
            'age': request.form['age'],
            'gender': request.form['gender'],
            'occupation': request.form['occupation'],
            'email': request.form['email']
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
        mood = int(request.form['mood'])
        sleep = float(request.form['sleep'])
        stress = int(request.form['stress'])
        exercise = request.form['exercise']
        notes = request.form.get('notes', '')
        
        row = {
            'survey_id': gen_id('s'),
            'user_id': user_id,
            'timestamp': now_iso(),
            'mood': str(mood),
            'sleep': str(sleep),
            'stress': str(stress),
            'exercise': exercise,
            'notes': notes
        }
        append_row(SURVEYS_CSV, row)
        flash('Encuesta registrada exitosamente.')
        return redirect(url_for('home'))
    return render_template('survey.html', users=users)

@app.route('/dashboard')
def dashboard():
    try:
        surveys = read_csv(SURVEYS_CSV)
        if surveys:
            # Extract data
            moods = [int(s['mood']) for s in surveys]
            stress_levels = [int(s['stress']) for s in surveys]
            sleep_hours = [float(s['sleep']) for s in surveys]
            exercise_counts = {}
            for s in surveys:
                ex = s['exercise']
                exercise_counts[ex] = exercise_counts.get(ex, 0) + 1
            
            # Create visualizations
            mood_plot = create_bar_plot(moods, 'Distribución de Estados de Ánimo')
            stress_plot = create_bar_plot(stress_levels, 'Niveles de Estrés')
            
            # Create sleep distribution plot
            plt.figure(figsize=(8, 4))
            plt.hist(sleep_hours, bins=10, edgecolor='black')
            plt.title('Distribución de Horas de Sueño')
            plt.xlabel('Horas')
            plt.ylabel('Frecuencia')
            # Save sleep plot to base64
            buf = io.BytesIO()
            plt.savefig(buf, format='png', dpi=100, bbox_inches='tight',
                       facecolor='white', edgecolor='none')
            plt.close()
            buf.seek(0)
            sleep_plot = f"data:image/png;base64,{base64.b64encode(buf.getvalue()).decode('utf-8')}"
            
            # Create exercise distribution pie chart
            exercise_plot = create_pie_plot(
                list(exercise_counts.values()),
                list(exercise_counts.keys()),
                'Distribución de Actividad Física'
            )
            
            # Calculate stats
            stats = {
                'total_surveys': len(surveys),
                'avg_mood': f"{np.mean(moods):.1f}",
                'avg_stress': f"{np.mean(stress_levels):.1f}",
                'avg_sleep': f"{np.mean(sleep_hours):.1f}",
                'exercise_summary': exercise_counts
            }
            
            # Add correlation analysis
            correlations = {
                'mood_stress': f"{np.corrcoef(moods, stress_levels)[0,1]:.2f}",
                'mood_sleep': f"{np.corrcoef(moods, sleep_hours)[0,1]:.2f}"
            }
            
            return render_template('dashboard.html',
                                stats=stats,
                                correlations=correlations,
                                plots={
                                    'mood_plot': mood_plot,
                                    'stress_plot': stress_plot,
                                    'sleep_plot': sleep_plot,
                                    'exercise_plot': exercise_plot
                                },
                                surveys=surveys)
            graphs = {
                'score_plot': score_plot,
                'risk_plot': risk_plot
            }
        else:
            graphs = {}
            stats = {}
            
    except Exception as e:
        print(f"Error loading dashboard: {e}")
        graphs = {}
        stats = {}
        surveys = []

    return render_template('dashboard.html',
                         graphs=graphs,
                         stats=stats,
                         surveys=surveys if 'surveys' in locals() else [])


@app.route('/recommendations_for_survey/<survey_id>')
def recommendations_for_survey(survey_id):
    """Generate simple recommendations based on a survey (mood/stress/sleep/exercise).
    This maps survey responses to a risk level and then returns the same template used by recommendations.
    """
    try:
        surveys = read_csv(SURVEYS_CSV) or []
        selected = None
        for s in surveys:
            if s.get('survey_id') == survey_id:
                selected = s
                break
        if not selected:
            flash('Encuesta no encontrada.')
            return redirect(url_for('dashboard'))

        # Simple rule-based risk mapping
        try:
            mood = int(selected.get('mood', 3))
            stress = int(selected.get('stress', 3))
        except Exception:
            mood = 3
            stress = 3

        # Determine canonical risk
        if mood <= 2 or stress >= 4:
            canonical = 'ALTO'
        elif mood == 3 or stress == 3:
            canonical = 'MEDIO'
        else:
            canonical = 'BAJO'

        base_resources = {
            'ALTO': ['Línea de ayuda psicológica (teléfono local)', 'Contactar a un orientador escolar o servicio de salud mental', 'Buscar atención profesional de urgencia si hay riesgo inmediato'],
            'MEDIO': ['Practicar técnicas de relajación (respiración, mindfulness)', 'Hablar con un amigo o familiar de confianza', 'Consultar con un profesional si los síntomas persisten'],
            'BAJO': ['Mantener hábitos saludables (sueño, ejercicio, alimentación)', 'Participar en actividades recreativas y mantener redes de apoyo']
        }

        resources = list(base_resources.get(canonical, ['No hay recomendaciones específicas disponibles.']))

        # Small contextual adjustments
        try:
            sleep_h = float(selected.get('sleep', 0))
            if sleep_h < 6:
                resources.insert(0, 'Mejorar higiene del sueño: buscar una rutina y reducir pantallas antes de dormir.')
            if selected.get('exercise') == 'no':
                resources.insert(0, 'Incluir algo de actividad física ligera hoy (caminar 20 minutos).')
        except Exception:
            pass

        return render_template('recommendations.html', risk_flag=canonical, resources=resources, survey=selected)
    except Exception as e:
        print(f"Error recommendations_for_survey: {e}")
        flash('Error al generar recomendaciones.')
        return redirect(url_for('dashboard'))

@app.route('/recommendations/<risk_flag>')
def recommendations(risk_flag):
    # Normalizar la etiqueta de riesgo para aceptar variantes (case-insensitive)
    def normalize(flag):
        if not flag:
            return None
        f = flag.strip().lower()
        if f in ('alto', 'high', 'high risk', 'high_risk', 'alta'):
            return 'ALTO'
        if f in ('medio', 'moderate', 'medium'):
            return 'MEDIO'
        if f in ('bajo', 'low', 'low risk', 'low_risk', 'baja'):
            return 'BAJO'
        return flag.upper()

    canonical = normalize(risk_flag)

    base_resources = {
        'ALTO': ['Línea de ayuda psicológica (teléfono local)', 'Contactar a un orientador escolar o servicio de salud mental', 'Buscar atención profesional de urgencia si hay riesgo inmediato'],
        'MEDIO': ['Practicar técnicas de relajación (respiración, mindfulness)', 'Hablar con un amigo o familiar de confianza', 'Consultar con un profesional si los síntomas persisten'],
        'BAJO': ['Mantener hábitos saludables (sueño, ejercicio, alimentación)', 'Participar en actividades recreativas y mantener redes de apoyo']
    }

    # Buscar encuesta asociada si se pasó survey_id en query string
    survey_id = request.args.get('survey_id')
    selected_survey = None
    try:
        surveys = read_csv(SURVEYS_CSV) or []
        if survey_id:
            for s in surveys:
                if s.get('survey_id') == survey_id:
                    selected_survey = s
                    break
        else:
            # intentar elegir la última encuesta con la misma etiqueta
            for s in reversed(surveys):
                if normalize(s.get('risk_flag')) == canonical:
                    selected_survey = s
                    break
    except Exception:
        selected_survey = None

    resources = list(base_resources.get(canonical, ['No hay recomendaciones específicas disponibles.']))

    # Ajustes personalizados según respuestas individuales si existe la encuesta
    if selected_survey:
        try:
            q1 = int(selected_survey.get('q1', 0))
            q2 = int(selected_survey.get('q2', 0))
            q3 = int(selected_survey.get('q3', 0))
            q4 = int(selected_survey.get('q4', 0))
            # Priorizar recomendaciones específicas
            if q2 <= 1:
                resources.insert(0, 'Revisar hábitos de sueño: establecer una rutina y evitar pantallas antes de dormir.')
            if q3 <= 1:
                resources.insert(0, 'Fortalecer redes de apoyo: hablar con un familiar, profesor o mentor de confianza.')
            if q4 >= 2:
                resources.insert(0, 'Técnicas para la concentración: dividir tareas, usar la técnica Pomodoro y pausas activas.')
            if q1 <= 1 and canonical == 'ALTO':
                resources.insert(0, 'Si hay señales de riesgo o pensamientos de daño, buscar ayuda profesional inmediatamente o comunicarse con una línea de emergencia.')
        except Exception:
            # Si no se pueden parsear las preguntas, continuar con las recomendaciones base
            pass

    return render_template('recommendations.html', risk_flag=risk_flag, resources=resources, survey=selected_survey)

if __name__ == '__main__':
    # Asegurar que el directorio data existe
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    # Iniciar la aplicación en modo debug
    app.run(debug=True, port=5000)
