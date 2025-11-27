seuil = 10 

try:
    note = float(input("Entrez la note de l'étudiant : "))
except ValueError:
    print("Saisie invalide.")
    exit(1)

if note < 0 or note > 20:
    print("Note hors plage.")
    exit(1)

if note >= 16:
    print("Mention Très Bien")
elif note >= 14:
    print("Mention Bien")
elif note >= 12:
    print("Mention Assez Bien")
elif note >= seuil:
    print("Admis")
else:
    print("Refusé")



