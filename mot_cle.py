mot_cle = "stop"
message = ""

while message.lower() != mot_cle:
    message = input("Tapez un message (ou 'stop' pour quitter) : ")
    
    if message.strip() == "":
        print("(Message vide ignoré)")
        continue
        
    if message.lower() != mot_cle:
        print(f"Vous avez saisi : {message}")

print("Boucle terminée, mot-clé détecté.")


