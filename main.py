from fonctions import ajouter_note, calculer_moyenne

notes = []
print("=== Gestion de notes ===")
ajouter_note(notes, "Python", 15)
ajouter_note(notes, "Java", 12)
print("Moyenne :", calculer_moyenne(notes))