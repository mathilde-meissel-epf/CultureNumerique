from fonctions import (ajouter_note, calculer_moyenne, charger,
                       meilleure_note, sauvegarder, supprimer_note)


def saisir_note(notes):
    matiere = input("Matière : ").strip()
    try:
        note = float(input("Note sur 20 : ").replace(",", "."))
    except ValueError:
        print("Ce n'est pas un nombre.")
        return
    if ajouter_note(notes, matiere, note):
        sauvegarder(notes)
        print("Note ajoutée.")
    else:
        print("La note doit être entre 0 et 20.")


def afficher_notes(notes):
    if not notes:
        print("Aucune note.")
    for numero, n in enumerate(notes, 1):
        print(f"{numero}. {n['matiere']} : {n['note']}")


def retirer_note(notes):
    afficher_notes(notes)
    if not notes:
        return
    try:
        numero = int(input("Numéro à supprimer : "))
    except ValueError:
        print("Ce n'est pas un numéro.")
        return
    if supprimer_note(notes, numero):
        sauvegarder(notes)
        print("Note supprimée.")
    else:
        print("Ce numéro n'existe pas.")


def main():
    notes = charger()
    while True:
        print("\n1. Ajouter  2. Afficher  3. Moyenne")
        print("4. Meilleure note  5. Supprimer  6. Quitter")
        choix = input("Choix : ")
        if choix == "1":
            saisir_note(notes)
        elif choix == "2":
            afficher_notes(notes)
        elif choix == "3":
            m = calculer_moyenne(notes)
            print("Aucune note." if m is None else f"Moyenne : {m:.2f}")
        elif choix == "4":
            meilleure = meilleure_note(notes)
            if meilleure is None:
                print("Aucune note.")
            else:
                print(f"{meilleure['matiere']} : {meilleure['note']}")
        elif choix == "5":
            retirer_note(notes)
        elif choix == "6":
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()