from flask import Flask, render_template_string
import pandas as pd
from sqlalchemy import create_engine
import os

app = Flask(__name__)

# -------------------------------
# CONFIGURATION DE LA BASE
# -------------------------------
dossier_projet = os.path.dirname(os.path.abspath(__file__))
SQLITE_DB = os.path.join(dossier_projet, "base_de_donnees.db")
TABLE_SQLITE = "donnees_excel"

engine = create_engine(f'sqlite:///{SQLITE_DB}')

# -------------------------------
# PAGE WEB PRINCIPALE
# -------------------------------
@app.route('/')
def afficher_donnees():
    try:
        # Lire les données depuis la base
        df = pd.read_sql(f"SELECT * FROM {TABLE_SQLITE}", con=engine)
        # Convertir en table HTML
        table_html = df.to_html(classes='table table-striped', index=False)
        return render_template_string("""
        <html>
            <head>
                <meta http-equiv="refresh" content="5">
                <title>Données en direct</title>
                <link rel="stylesheet"
                      href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
            </head>
            <body class="p-4">
                <h2 class="mb-4 text-center">📊 Données importées depuis Excel (mise à jour automatique)</h2>
                {{ table_html|safe }}
                <p class="text-center mt-3 text-muted">Mise à jour automatique toutes les 5 secondes.</p>
            </body>
        </html>
        """, table_html=table_html)
    except Exception as e:
        return f"<h3>Erreur lors de la lecture de la base : {e}</h3>"

# -------------------------------
# LANCEMENT DU SERVEUR
# -------------------------------
if __name__ == '__main__':
    app.run(debug=True)
