from user_interface.input_handling import get_input
import pickle 
import user_interface.menus as menus
import csv
import os

''' Erstellt von Pascal '''

USER_FILE = "data/userdata.csv"

def create_account():
    if not os.path.exists(USER_FILE):
        with open(USER_FILE, "w", newline="", encoding='utf-8') as login_data:
            writer = csv.writer(login_data)
            writer.writerow(["username", "password"])

    print("\nHinweis: 'Anna' und 'anna' sind zwei verschiedene Benutzernamen. Die Grosskleinschreibung zählt.")
    username = get_input("Bitte gebe einen Benutzernamen ein: ")
    password = get_input("Bitte gebe ein Passwort ein: ")

    if username.strip() == "" or password.strip() == "":
        print("Benutzername und Passwort dürfen nicht leer sein.")
        input("\n[Enter drücken, um zur Startausgabe zu gelangen]")
        return

    with open(USER_FILE, "r", newline="", encoding='utf-8') as login_data:
        reader = csv.reader(login_data)
        for row in reader: 
            if row and row[0] == username:
                print("Diesen Benutzernamen gibt es schon")
                input("\n[Enter drücken, um zur Startausgabe zu gelangen]")
                return
            
    with open(USER_FILE, "a", newline="", encoding='utf-8') as login_data:
        writer = csv.writer(login_data)
        writer.writerow([username, password])
        print("Der Benutzer wurde erfolgreich angelegt")    
        input("\n[Enter drücken, um weiterzufahren]")
    menus.show_account_menu(username) 


def change_username_and_password():
    if not os.path.exists(USER_FILE):
        with open(USER_FILE, "w", newline="", encoding='utf-8') as login_data:
            writer = csv.writer(login_data)
            writer.writerow(["username", "password"])

    username = get_input("Benutzername: ")
    password = get_input("Passwort: ")

    with open(USER_FILE, "r", newline="", encoding='utf-8') as loaded_data:
        reader = csv.reader(loaded_data)
        all_data = list(reader)

    # 1. Nur suchen und merken
    user_row = None
    for row in all_data:
        if row and row[0] == username and row[1] == password:
            user_row = row

    # 2. Erst nach der Schleife entscheiden
    if user_row is None:
        print("Benutzername oder Passwort falsch!")
        input("\n[Enter drücken, um zur Startausgabe zu gelangen]")
        return
        

    anwser = get_input("Wollen Sie (A) Benutzernamen oder (B) Passwort ändern? ")

    if anwser == "A" or anwser == "a":
        new_unsername = get_input("Neuer Benutzername: ")
        for other_row in all_data:
            if other_row and other_row[0] == new_unsername:
                print("Benutzernamen schon vergeben")
                input("\n[Enter drücken, um zur Startausgabe zu gelangen]")
                return
                
        user_row[0] = new_unsername
        print("Benutzername wurde geändert.")
        with open(USER_FILE, "w", newline="", encoding='utf-8') as login_data:
                writer = csv.writer(login_data)
                writer.writerows(all_data)
        menus.show_account_menu(new_unsername)

    elif anwser == "B" or anwser == "b":
        new_password = get_input("Neues Passwort: ")
        user_row[1] = new_password
        print("Passwort wurde geändert.")
        with open(USER_FILE, "w", newline="", encoding='utf-8') as login_data:
                writer = csv.writer(login_data)
                writer.writerows(all_data)
        menus.show_account_menu(username)

    else:
        print("Ungültige Auswahl.")
        input("\n[Enter drücken, um zur Startausgabe zu gelangen]")
        return


def delete_user():
    if not os.path.exists(USER_FILE):
        print("Es gibt noch keine Benutzer.")
        return

    username = get_input("Benutzername: ")
    password = get_input("Passwort: ")

    with open(USER_FILE, "r", newline="", encoding='utf-8') as loaded_data:
        reader = csv.reader(loaded_data)
        all_data = list(reader)

    # 1. Nur suchen und merken
    user_row = None
    for row in all_data:
        if row and row[0] == username and row[1] == password:
            user_row = row

    # 2. Erst nach der Schleife entscheiden
    if user_row is None:
        print("Benutzername oder Passwort falsch!")
        return

    anwser = get_input("Willst du deinen Account wirklich löschen? (J/N) ")
    if anwser != "J" and anwser != "j":
        print("Löschen abgebrochen.")
        return

    # 3. Zeile aus der Liste entfernen
    all_data.remove(user_row)

    # 4. Liste zurück in die Datei schreiben
    with open(USER_FILE, "w", newline="", encoding='utf-8') as login_data:
        writer = csv.writer(login_data)
        writer.writerows(all_data)

    print("Der Account " + username + " wurde gelöscht.")
    input("\n[Enter drücken, um zur Startausgabe zu gelangen]")
        