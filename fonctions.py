import json
import os

FICHIER = "notes.json"


def ajouter_note(notes, matiere, note):
    """Ajoute une note comprise entre 0 et 20."""
    if not 0 <= note <= 20:
        return False
    notes.append({"matiere": matiere, "note": note})
    return True


def supprimer_note(notes, numero):
    """Supprime la note portant ce numéro (à partir de 1)."""
    if not 1 <= numero <= len(notes):
        return False
    del notes[numero - 1]
    return True


def calculer_moyenne(notes):
    """Renvoie la moyenne, ou None s'il n'y a aucune note."""
    if not notes:
        return None
    return sum(n["note"] for n in notes) / len(notes)


def meilleure_note(notes):
    """Renvoie la meilleure note, ou None s'il n'y a aucune note."""
    if not notes:
        return None
    return max(notes, key=lambda n: n["note"])


def sauvegarder(notes, fichier=FICHIER):
    """Enregistre les notes dans un fichier JSON."""
    with open(fichier, "w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False)


def charger(fichier=FICHIER):
    """Relit les notes enregistrées."""
    if not os.path.exists(fichier):
        return []
    with open(fichier, encoding="utf-8") as f:
        return json.load(f)