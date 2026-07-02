"""
train.py
Entraîne un modèle de classification sur le dataset Iris
et sauvegarde le modèle dans model.joblib.
"""

import joblib
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

MODEL_PATH = "model.joblib"


def main():
    # Charger le dataset
    data = load_iris()
    X, y = data.data, data.target

    # Séparer les données
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Entraîner le modèle
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # Sauvegarder le modèle
    joblib.dump(model, MODEL_PATH)
    print(f"Modèle sauvegardé dans : {MODEL_PATH}")


if __name__ == "__main__":
    main()
