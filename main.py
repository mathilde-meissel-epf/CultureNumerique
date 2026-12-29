from fonctions import ajouter_note, calculer_moyenne, charger, sauvegarder

notes = charger()
print("=== Gestion de notes ===")
matiere = input("Matière : ")
note = float(input("Note sur 20 : "))
if ajouter_note(notes, matiere, note):
    sauvegarder(notes)
print("Moyenne :", calculer_moyenne(notes))