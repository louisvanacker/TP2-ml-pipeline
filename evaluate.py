"""
evaluate.py
Charge le modèle entraîné, calcule les performances
et génère un rapport dans le dossier reports/.
"""

import os
import joblib
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

MODEL_PATH = "model.joblib"
REPORT_PATH = os.path.join("reports", "report.txt")


def main():
    # Charger le modèle
    model = joblib.load(MODEL_PATH)

    # Charger et séparer les données (même seed que train.py)
    data = load_iris()
    X, y = data.data, data.target
    _, X_test, _, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Calculer les performances
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred, target_names=data.target_names)

    print(f"Accuracy = {accuracy:.2f}")
    print(report)

    # Générer le rapport
    os.makedirs("reports", exist_ok=True)
    with open(REPORT_PATH, "w") as f:
        f.write(f"Accuracy = {accuracy:.2f}\n\n")
        f.write("Classification Report :\n")
        f.write(report)

    print(f"Rapport généré dans : {REPORT_PATH}")

    # Retourner l'accuracy pour la pipeline
    return accuracy


if __name__ == "__main__":
    main()
