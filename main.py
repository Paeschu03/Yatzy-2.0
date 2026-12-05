import user_management
import data_model.dice as dice
import game_logics.end_game as end_game
import login
import user_interface.menus as menus
import user_interface.tutorial as tutorial
import game_logics.game as game
import pickle
from user_interface.input_handling import get_input, BackToMenu
import game_logics.game_stats as game_stats


#------------------------------------------------------------------------------------#
#-------------------------DEKLARATION METHONEN UND VARIABELN-------------------------#
#------------------------------------------------------------------------------------#
def check_start_menu_answer(user_answer):
    ''' Erstellt von Pascal '''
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


#------------------------------------------------------------------------------------#
#--------------------------------START DES PROGRAMMS---------------------------------#
#------------------------------------------------------------------------------------#

''' Erstellt von Pascal '''

#Willkommensausgabe
menus.show_program_explanation()
while True:
    try:
        user_answer = menus.show_start_menu() #gibt die Antwort der Startausgabe zurück
        check_start_menu_answer(user_answer) #Überprüft die Antwort des Benutzer und leitet entsprechend weiter
    except BackToMenu:
        print("\nDu hast abgebrochen." \
        "")
        input("\n[Enter drücken, um zum Startausgabe zu gelangen]")

