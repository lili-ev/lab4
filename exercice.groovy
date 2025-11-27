def systeme_notes_simple():

    seuil = 10
    notes = []
    max_notes = 10

    print(f"Seuil : {seuil}/20 | Maximum : {max_notes} notes")
    print("Tapez 'stop' pour terminer\n")
    
    compteur = 0
    while compteur < max_notes:
        entree = input(f"Note {compteur + 1}/{max_notes} : ").strip()
        
        if entree.lower() == "stop":
            break
            
        try:
            note = float(entree)
            if 0 <= note <= 20:
                notes.append(note)
                compteur += 1
                print(f"Note {note}/20 ajoutée")
            else:
                print("La note doit être entre 0 et 20")
        except ValueError:
            print("Veuillez entrer un nombre valide")
    
    if notes:
        moyenne = sum(notes) / len(notes)
        admis = sum(1 for note in notes if note >= seuil)
        
        if moyenne >= 16:
            mention = "Très bien"
        elif moyenne >= 14:
            mention = "Bien"
        elif moyenne >= 12:
            mention = "Assez bien"
        elif moyenne >= 10:
            mention = "Passable"
        else:
            mention = "Insuffisant"
            
        print(f"Notes saisies : {len(notes)}")
        print(f"Moyenne : {moyenne:.2f}/20 - {mention}")
        print(f"Admis : {admis}/{len(notes)}")
        
        print(f"\nDétail par étudiant :")
        for index, note in enumerate(notes, start=1):
            statut = "Admis" if note >= seuil else "Refusé"
            print(f"Étudiant {index} : {note}/20 → {statut}")
    else:
        print("Aucune note valide saisie")


