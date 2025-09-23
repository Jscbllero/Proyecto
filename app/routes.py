from flask import Blueprint, render_template, request, redirect, url_for, flash
import pandas as pd
from pathlib import Path
from src.scripts.utils import gen_id, now_iso
from src.scripts.storage import append_row

main = Blueprint('main', __name__)

BASE_DIR = Path(__file__).resolve().parent.parent
USERS_FILE = BASE_DIR / "data" / "users_sample.csv"
SURVEYS_FILE = BASE_DIR / "data" / "surveys_sample.csv"


@main.route("/")
def index():
    return render_template("index.html")


@main.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        age = request.form.get("age")

        if name and age:
            append_row(USERS_FILE, {
                "id": gen_id(),
                "name": name,
                "age": age,
                "registered_at": now_iso()
            })
            flash("Usuario registrado correctamente ✅")
            return redirect(url_for("main.index"))
        else:
            flash("Faltan datos")

    return render_template("register.html")


@main.route("/survey", methods=["GET", "POST"])
def survey():
    if request.method == "POST":
        user_id = request.form.get("user_id")
        mood = request.form.get("mood")
        sleep_hours = request.form.get("sleep_hours")

        if user_id and mood and sleep_hours:
            append_row(SURVEYS_FILE, {
                "user_id": user_id,
                "mood": mood,
                "sleep_hours": sleep_hours,
                "date": now_iso()
            })
            flash("Encuesta guardada correctamente ✅")
            return redirect(url_for("main.index"))
        else:
            flash("Faltan datos")

    # cargar usuarios para el selector
    df = pd.read_csv(USERS_FILE) if USERS_FILE.exists() else pd.DataFrame()
    users = df.to_dict("records") if not df.empty else []
    return render_template("survey.html", users=users)

@main.route("/dashboard")
def dashboard():
    if SURVEYS_FILE.exists():
        df = pd.read_csv(SURVEYS_FILE)

        # Convertir fechas si existen
        if "date" in df.columns:
            df["date"] = pd.to_datetime(df["date"])

        # Gráfica 1: evolución del ánimo promedio en el tiempo
        import plotly.express as px
        mood_trend = (
            df.groupby("date")["mood"]
            .mean()
            .reset_index()
        )
        fig1 = px.line(mood_trend, x="date", y="mood", title="Evolución del estado de ánimo")
        graph1 = fig1.to_html(full_html=False)

        # Gráfica 2: distribución de horas de sueño
        fig2 = px.histogram(df, x="sleep_hours", nbins=8, title="Distribución de horas de sueño")
        graph2 = fig2.to_html(full_html=False)

        # Datos en tabla
        data = df.to_dict("records")
    else:
        data = []
        graph1 = graph2 = None

    return render_template("dashboard.html", data=data, graph1=graph1, graph2=graph2)

