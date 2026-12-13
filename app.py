import json
import groq
from flask import Flask, render_template, request
from markdown_it import MarkdownIt
from main import MODELS, analyze_logs_with_ai, count_failed_logins, count_failed_logins_by_ip, detect_suspicious_ips

app = Flask(__name__)

# Fichiers limités à 2 Mo
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024

markdown = MarkdownIt("js-default", {"html": False})

@app.route("/")
def index():
    return render_template("index.html", models=MODELS)


@app.route("/analyse", methods=["POST"])
def analyse():
    model = request.form.get("model")
    file = request.files.get("logfile")

    # Vérifications côté serveur : le navigateur peut être contourné
    if model not in MODELS:
        return render_template("index.html", models=MODELS, error="Modèle d'IA inconnu.")

    if file is None or not file.filename.endswith(".json"):
        return render_template("index.html", models=MODELS, error="Choisis un fichier .json.")

    try:
        data = json.load(file)
    except ValueError:
        return render_template("index.html", models=MODELS, error="Le fichier n'est pas un JSON valide.")

    if not isinstance(data, list):
        return render_template("index.html", models=MODELS, error="Le fichier doit contenir une liste d'événements.")

    for event in data:
        if not isinstance(event, dict) or "event_id" not in event or "ip" not in event:
            return render_template("index.html", models=MODELS, error="Chaque événement doit contenir event_id et ip.")

    # Moteur Python
    failed_by_ip = count_failed_logins_by_ip(data)
    suspicious_ips = detect_suspicious_ips(failed_by_ip)

    # Analyse IA : on affiche notre propre message d'erreur, jamais le détail de l'exception
    ai_html = None
    ai_error = None
    try:
        ai_html = markdown.render(analyze_logs_with_ai(data, model))
    except groq.GroqError:
        ai_error = "L'analyse IA a échoué : vérifie la clé API (GROQ_KEY), ta connexion internet, ou réessaie plus tard."

    return render_template(
        "index.html",
        models=MODELS,
        selected_model=model,
        filename=file.filename,
        total_events=len(data),
        failed_logins=count_failed_logins(data),
        failed_by_ip=failed_by_ip,
        suspicious_ips=suspicious_ips,
        ai_html=ai_html,
        ai_error=ai_error,
    )


if __name__ == "__main__":
    app.run(debug=False)
