import user_management
import dice
import end_game
import login
import menus
import tutorial
import game
import pickle
from input_handling import get_input, BackToMenu
import game_stats


#------------------------------------------------------------------------------------#
#-------------------------DEKLARATION METHONEN UND VARIABELN-------------------------#
#------------------------------------------------------------------------------------#
def check_start_menu_answer(user_answer):
    if user_answer == "a":
        tutorial_choice = get_input("Möchtest du noch ein kurzes Tutorial durchführen? Ja/Nein: ")
        if tutorial_choice is None:
            return

        tutorial_choice = tutorial_choice.strip().lower()
        if tutorial_choice == "ja":
            tutorial.start_tutorial()

        elif tutorial_choice == "nein": 
            game.start_game()

                
    elif user_answer == "b":
        user_management.create_account()

    elif user_answer == "c":
        login.login()

    elif user_answer == "d":
        exit()

    elif user_answer != 'a' or user_answer != 'b' or user_answer != 'c' or user_answer != 'd':
        print("Eingabe trifft auch keine Menüoption")
        user_answer = menus.show_start_menu()
        check_start_menu_answer(user_answer)
    

        #menues.eingeloggte_ausgabe(name)


#------------------------------------------------------------------------------------#
#--------------------------------START DES PROGRAMMS---------------------------------#
#------------------------------------------------------------------------------------#

#Willkommensausgabe
menus.show_program_explanation()
while True:
    try:
        user_answer = menus.show_start_menu() #gibt die Antwort der Startausgabe zurück
        check_start_menu_answer(user_answer) #Überprüft die Antwort des Benutzer und leitet entsprechend weiter
    except BackToMenu:
        print("\nDu hast das Spiel abgebrochen." \
        "")
        input("\n[Enter drücken, um zum Startmenü zu gelangen]")
