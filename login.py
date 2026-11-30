import pickle 
import menus
import csv
import os
from input_handling import get_input


# loaded_user_data = {"anna": "1234", "ben": "geheim"}
# with open('userdata.pkl', 'wb') as userdata:
 #   pickle.dump(loaded_user_data, userdata)

USER_FILE = "userdata.csv" # Dateiname nur an einer Stelle, falls er sich verändert, muss man nur hier anpassen

def login():
    if not os.path.exists(USER_FILE):
        print("Sie können nicht eingeloggt werden, da noch keine Daten vorhanden sind")
        menus.show_start_menu()

    username = input("Benutzername: ")
    password = input("Passwort: ")

    with open(USER_FILE, "r", newline="", encoding="utf-8") as loaded_login_data:
        reader = csv.reader(loaded_login_data)
        for row in reader:
            if row and row[0] == username and row[1] == password: 
                print("Willkommen: ", username)
                menus.show_account_menu()
    print("Benutzername oder Passwort ist falsch!")
    login()



    

