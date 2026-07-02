"""
run_pipeline.py
Moteur CI/CD simplifié.
Lit pipeline.yml et exécute les étapes dans l'ordre.
"""

import os
import sys
import shutil
import subprocess
import yaml
from datetime import datetime

LOG_FILE = "pipeline.log"


def log(message):
    """Affiche et écrit dans le fichier de logs."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {message}"
    print(line)
    with open(LOG_FILE, "a") as f:
        f.write(line + "\n")


def read_accuracy(report_path):
    """Lit l'accuracy depuis le rapport généré."""
    with open(report_path, "r") as f:
        first_line = f.readline().strip()
    # Format attendu : "Accuracy = 0.96"
    accuracy = float(first_line.split("=")[1].strip())
    return accuracy


def run_step(step, threshold):
    """Exécute une étape de la pipeline."""
    name = step["name"]
    step_type = step.get("type", "command")

    # Étape standard : exécution d'une commande
    if step_type == "command":
        command = step["command"]
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode != 0:
            log(f"[{name}] ERREUR")
            log(result.stderr)
            return False, None
        log(f"[{name}] OK")
        return True, None

    # Étape de validation : vérification du seuil
    elif step_type == "validation":
        report_path = step["report"]
        step_threshold = step.get("threshold", threshold)
        try:
            accuracy = read_accuracy(report_path)
            if accuracy >= step_threshold:
                log(f"[{name}] OK — Accuracy = {accuracy:.2f} >= seuil {step_threshold}")
                return True, accuracy
            else:
                log(f"[{name}] ECHEC — Accuracy = {accuracy:.2f} < seuil {step_threshold}")
                return False, accuracy
        except Exception as e:
            log(f"[{name}] ERREUR lecture rapport : {e}")
            return False, None

    # Étape de déploiement : copie du modèle
    elif step_type == "deploy":
        source = step["source"]
        destination = step["destination"]
        try:
            os.makedirs(os.path.dirname(destination), exist_ok=True)
            shutil.copy(source, destination)
            log(f"[{name}] OK — Modèle copié vers {destination}")
            return True, None
        except Exception as e:
            log(f"[{name}] ERREUR déploiement : {e}")
            return False, None

    else:
        log(f"[{name}] Type inconnu : {step_type}")
        return False, None


def main():
    # Initialiser le fichier de logs
    with open(LOG_FILE, "w") as f:
        f.write(f"=== Pipeline démarrée le {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ===\n")

    # Lire le fichier YAML
    with open("pipeline.yml", "r") as f:
        config = yaml.safe_load(f)

    pipeline = config["pipeline"]
    steps = pipeline["steps"]
    threshold = pipeline.get("threshold", 0.90)

    log(f"[PIPELINE] Démarrage : {pipeline['name']}")
    log(f"[PIPELINE] Seuil de validation : {threshold}")

    accuracy = None

    # Exécuter les étapes dans l'ordre
    for step in steps:
        success, result = run_step(step, threshold)
        if result is not None:
            accuracy = result
        if not success:
            log("[PIPELINE] ECHEC")
            sys.exit(1)

    # Résultat final
    if accuracy is not None:
        log(f"[EVALUATE] Accuracy = {accuracy:.2f}")
    log("[PIPELINE] SUCCESS")


if __name__ == "__main__":
    main()
