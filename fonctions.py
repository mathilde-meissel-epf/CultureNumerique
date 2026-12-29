def ajouter_note(notes, matiere, note):
    """Ajoute une note comprise entre 0 et 20."""
    if not 0 <= note <= 20:
        return False
    notes.append({"matiere": matiere, "note": note})
    return True


def calculer_moyenne(notes):
    """Renvoie la moyenne, ou None s'il n'y a aucune note."""
    if not notes:
        return None
    return sum(n["note"] for n in notes) / len(notes)