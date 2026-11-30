import pickle 
import menus
import csv
import os
from input_handling import get_input


# loaded_user_data = {"anna": "1234", "ben": "geheim"}
# with open('userdata.pkl', 'wb') as userdata:
 #   pickle.dump(loaded_user_data, userdata)

USER_FILE = "userdata.csv" # Dateiname nur an einer Stelle, falls er sich verändert, muss man nur hier anpassen

def check_login(username, password):
    try:
        # utf-8, damit Namen mit ä, ö, ü gefunden werden
        with open(USER_FILE, "r", newline="", encoding="utf-8") as file:
            for row in csv.reader(file):
                # len(row) >= 2, damit leere Zeilen keinen Fehler auslösen
                if len(row) >= 2 and row[0] == username and row[1] == password:
                    return True
    except FileNotFoundError:
        return False
    return False


def ask_not_empty(text):
    while True:
        answer = get_input(text)
        if answer is None:
            return None
        answer = answer.strip()   # Leerzeichen entfernen, damit " Anna" auch gefunden wird
        if answer != "":
            return answer
        print("⚠️ Die Eingabe darf nicht leer sein.")


def login():
    print("\n--- Einloggen --- (X + Enter = zurück zur Startausgabe)")
    while True: #Schleife, damit man bei falschen Daten erneut eingeben kann
        username = ask_not_empty("Benutzername: ")
        password = ask_not_empty("Passwort: ")

        if check_login(username, password):
            print("Willkommen:", username)
            menus.show_account_menu()
            return #Damit die Funktion beendet wird, sonst würde sie erneut nach Benutzername und Passwort fragen
        else:
            print("Benutzername oder Passwort ist falsch. Bitte erneut versuchen.")
 

