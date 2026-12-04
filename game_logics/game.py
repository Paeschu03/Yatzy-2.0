import data_model.dice as dice
import random
import result_calculation_logic.scorecard as scorecard
import game_logics.end_game as end_game
from user_interface.input_handling import get_input

round_number = 0

def start_game(user=None):
    ''' Erstellt von Pia '''
    new_scorecard = scorecard.create_scorecard()
    print()
    print("---- SPIEL BEGINNT ----")
    print()

    while None in new_scorecard.values():
        print("\033[H\033[2J\033[3J", end="")
        throw = roll_dice()
        show_dice(throw, "")
        throw = keep_dice(throw)
        result = scorecard.select_category_after_roll(new_scorecard, throw, 3)
        if result is None: 
            return new_scorecard
        if None in new_scorecard.values():
            input("\n[Enter drücken für die nächste Runde]")

    total_points = scorecard.calculate_total(new_scorecard)
    print()
    print()
    print("========================================")
    print("             SPIEL BEENDET")
    print("========================================")
    print()
    print("     Deine Gesamtpunktzahl:", total_points, "Punkte")
    print()
    print("========================================")
    end_game.end_game(user, total_points)
    return new_scorecard

def roll_dice():
    ''' Erstellt von Pia '''
    dice = []
    for i in range (5):
        dice.append(random.randint(1, 6))
    return dice

def show_dice(dice_list, marked):
    ''' Erstellt von Pia '''
    for row in range(5):
        row_text = ""
        for number in dice_list:
            key = ("dice_" + str(number))
            image = dice.dice_design[key]
            row_text = row_text + image[row] + ""
        print(row_text)
    letters_dice = ""
    for letter in "ABCDE":
        if letter in marked:
            letters_dice = letters_dice + "    (" + letter + "*)   "
        else:
            letters_dice = letters_dice + "    (" + letter + ")    "
    print(letters_dice)

def keep_dice(dice_list): 
    ''' Erstellt von Pia '''
    for attempt in range(2):
        dice_to_keep = get_input("Welche Würfel möchtest du behalten? (Eingabe mit Buchstaben oder Enter für keinen): ")
        dice_to_keep = dice_to_keep.upper()
        for index in range(5):
            letter = "ABCDE"[index]
            if letter in dice_to_keep:
                print(letter + " - wird behalten")
            else:
                print(letter + " - wird neu geworfen")
                dice_list[index] = random.randint(1, 6)
        print()
        print()
        print("Runde ", str(attempt + 2), " von 3")
        show_dice(dice_list, dice_to_keep)
    return dice_list 