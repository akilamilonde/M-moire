from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

model = joblib.load("modele_qos_pipeline.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    data = {
        "Protocol": request.form["Protocol"],
        "Application": request.form["Application"],
        "Packet_Size": float(request.form["Packet_Size"]),
        "Packet_Rate": float(request.form["Packet_Rate"]),
        "Throughput": float(request.form["Throughput"]),
        "Bandwidth_Usage": float(request.form["Bandwidth_Usage"]),
        "Latency": float(request.form["Latency"]),
        "Jitter": float(request.form["Jitter"]),
        "Packet_Loss": float(request.form["Packet_Loss"]),
        "Link_Utilization": float(request.form["Link_Utilization"]),
        "Active_Users": float(request.form["Active_Users"]),
        "QoS_Class": request.form["QoS_Class"]
    }

    df = pd.DataFrame([data])

    prediction = model.predict(df)[0]

    if prediction == "Normal":
        titre = "🟢 Réseau en bon état"
        couleur = "green"
        conseils = [
            "Le réseau fonctionne normalement.",
            "Maintenir la surveillance des performances.",
            "Effectuer des contrôles périodiques."
        ]

    elif prediction == "Congested":
        titre = "🟠 Congestion détectée"
        couleur = "orange"
        conseils = [
            "Réduire le trafic non prioritaire.",
            "Prioriser les flux VoIP et vidéo.",
            "Répartir la charge sur plusieurs liens.",
            "Contrôler l'utilisation de la bande passante.",
            "Vérifier les équipements réseau."
        ]

    else:
        titre = "🔴 Situation critique"
        couleur = "red"
        conseils = [
            "Intervenir immédiatement.",
            "Identifier la source de la congestion.",
            "Bloquer les flux non essentiels.",
            "Vérifier les routeurs et les commutateurs.",
            "Alerter l'administrateur réseau."
        ]

    return render_template(
        "result.html",
        prediction=prediction,
        titre=titre,
        couleur=couleur,
        conseils=conseils
    )



    return render_template(
        "result.html",
        prediction=prediction
    )


if __name__ == "__main__":
    app.run(debug=True)