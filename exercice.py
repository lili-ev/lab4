def saisir_notes():

    notes = []
    compteur = 0
    max_notes = 10
    
    print(f"Maximum {max_notes} notes - Tapez 'stop' pour terminer\n")
    
    while compteur < max_notes:
        entree = input(f"Note {compteur + 1}/{max_notes} : ").strip()
        
        if entree.lower() == "stop":
            break
            
        try:
            note = float(entree)
            if note < 0 or note > 20:
                print("Note doit être entre 0 et 20")
                continue  
                
            notes.append(note)
            compteur += 1
            print(f"Note {note} ajoutée")
            
        except ValueError:
            print("Veuillez entrer un nombre")
            continue 
            
    else:
        print("✓ Maximum de notes atteint")
    
    return notes

def calculer_mention(moyenne):
    if moyenne >= 16:
        return "Très bien"
    elif moyenne >= 14:
        return "Bien"
    elif moyenne >= 12:
        return "Assez bien"
    elif moyenne >= 10:
        return "Passable"
    else:
        return "Insuffisant"

def afficher_resultats(notes, seuil=10):
    if not notes:
        print("Aucune note à afficher")
        return
    
    moyenne = sum(notes) / len(notes)
    mention = calculer_mention(moyenne)
    
    print(f"Moyenne : {moyenne:.2f}/20 - {mention}")
    print(f"Notes saisies : {len(notes)}")
    
    print(f"\nDétail par étudiant :")
    for i, note in enumerate(notes, 1):
        statut = "Admis" if note >= seuil else "Refusé"
        print(f"Étudiant {i} : {note}/20 → {statut}")
        
if __name__ == "__main__":
    notes = saisir_notes()
    afficher_resultats(notes)