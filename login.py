import pickle 
import menus
import csv
import os

datei = "userdata.csv"


#Spieler können sich in dieser Funktion einloggen. Es wird bewusst nicht angegeben
#ob das Passwort oder der Benutzernamen falsch ist. Sonst kann man einfach durchprobierne
def login():
    data_is_magin = False
    if not os.path.exists(datei):
        print("Sie können nicht eingeloggt werden, da noch keine Daten vorhanden sind")
        menus.show_start_menu()

    username = input("Benutzername: ")
    password = input("Passwort: ")

    with open(datei, "r", newline="") as loaded_login_data:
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
 

