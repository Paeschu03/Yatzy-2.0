import pickle 
import menus
import csv
import os
from input_handling import get_input


<<<<<<< HEAD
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
        if username is None:
            return None
        password = ask_not_empty("Passwort: ")
        if password is None:
            return None

        if check_login(username, password):
            print("Willkommen:", username)
            menus.show_account_menu()
            return
        else:
            print("Benutzername oder Passwort ist falsch. Bitte erneut versuchen.")
    if not os.path.exists(USER_FILE):
=======
datei = "userdata.csv"


#Spieler können sich in dieser Funktion einloggen. Es wird bewusst nicht angegeben
#ob das Passwort oder der Benutzernamen falsch ist. Sonst kann man einfach durchprobierne
def login():
    data_is_magin = False
    if not os.path.exists(datei):
>>>>>>> 725e1bf9ea30c21da380f4d47fabac744eec7406
        print("Sie können nicht eingeloggt werden, da noch keine Daten vorhanden sind")
        menus.show_start_menu()

    username = input("Benutzername: ")
    password = input("Passwort: ")

    with open(USER_FILE, "r", newline="", encoding="utf-8") as loaded_login_data:
        reader = csv.reader(loaded_login_data)
        for row in reader:
            if row and row[0] == username and row[1] == password: 
                data_is_magin = True
                print("Willkommen: ", username)
                menus.show_account_menu()
        if data_is_magin == False: 
            print("Benutzername oder Passwort ist falsch!")
            login()
        else:
            return
 

