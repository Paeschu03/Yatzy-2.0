from user_interface.input_handling import get_input
from result_calculation_logic.scoring import calculate_points
from result_calculation_logic.game_labels import CATEGORIES, LETTERS, SIXES


#-------------------------BONUS---------------------------------#
# Ab 63 Punkten im oberen Teil (Einser bis Sechser) gibt es 50 Bonuspunkte
BONUS_LIMIT = 63
BONUS_POINTS = 50

#-------------------------PUNKTEBLATT ERSTELLEN---------------------------------#
def create_scorecard():
    '''Erstellt von Dilara
    Erstellt ein leeres Punkteblatt: alle Kombinationen sind noch offen (None).'''
    scorecard = {}
    for category in CATEGORIES:
        scorecard[category] = None
    return scorecard

#-------------------------PUNKTE BERECHNUNG---------------------------------#
def calculate_upper_sum(scorecard):
    ''' Erstellt von Dilara
    Zählt die Punkte von Einser bis Sechser zusammen.'''
    total = 0
    for category in CATEGORIES[:6]:  # Die ersten 6 Kombinationen sind die oberen Kategorien (Einser bis Sechser)
        if scorecard[category] is not None:
            total += scorecard[category]
    return total

def calculate_bonus(scorecard):
    ''' Erstellt von Dilara
    Gibt 50 Bonuspunkte, wenn der obere Teil mindestens 63 Punkte hat.'''
    if calculate_upper_sum(scorecard) >= BONUS_LIMIT:
        return BONUS_POINTS
    return 0

def calculate_total(scorecard):
    ''' Erstellt von Dilara
    Rechnet alle Punkte plus Bonus zusammen und gibt die Gesamtpunktzahl zurück.'''
    total = 0
    for category in CATEGORIES:
        if scorecard[category] is not None:
            total += scorecard[category]
    return total + calculate_bonus(scorecard)

#-------------------------ÜBERSICHT ANZEIGEN---------------------------------#
def show_scorecard(scorecard,dice=None):
    ''' Erstellt von Dilara
    Zeigt alle offenen und belegten Kombinationen mit Punkten und der Gesamtpunktzahl.'''
    print("Übersicht der Kombinationen:")
    for index in range(len(CATEGORIES)):
        category = CATEGORIES[index]
        letter = LETTERS[index]
        if scorecard[category] is None:
            # offene Kombination
            if dice is None:
                print(letter, "-", category, "- offen")
            else:
                print(letter, "-", category, "- offen (möglich:", calculate_points(category, dice), "Punkte)")
        else:
            # Belegte Kombination mit Punkten
            print(letter, "-", category, "-", scorecard[category], "Punkte")

        # Nach den Sechsern: Zwischensumme und Bonus anzeigen
        if category == SIXES:
            print(" Summe oben:", calculate_upper_sum(scorecard), "Punkte (Bonus ab 63)")
            print(" Bonus:", calculate_bonus(scorecard), "Punkte")

    print("Gesamtpunktzahl:", calculate_total(scorecard), "Punkte")

#-------------------------KOMBINATION AUSWÄHLEN UND EINTRAGEN---------------------------------#
def record_category(scorecard, dice, choice):
    ''' Erstellt von Dilara
    Trägt die Punkte für den gewählten Buchstaben ein.
    Gibt True zurück, wenn es geklappt hat, sonst False.'''
    for index in range(len(LETTERS)):
        if choice == LETTERS[index]:
            category = CATEGORIES[index]

            # Belegte Kombinationen dürfen nicht erneut gewählt werden
            if scorecard[category] is not None:
                print("Diese Kombination ist bereits belegt.")
                return False
            
            # Punkte berechnen und im Punkteblatt speichern
            points = calculate_points(category, dice)
            scorecard[category] = points
            print("Du hast", category, "ausgewählt:", points, "Punkte")
            return True

    # Kein passender Buchstabe gefunden
    print("Bitte einen Buchstaben von a bis o eingeben.")
    return False

def select_category_after_roll(scorecard, dice, throw_number):
    ''' Erstellt von Dilara, Eingabetext angepasst von Pia'''
    show_scorecard(scorecard)
    while True:
        if throw_number < 3:
            print("W = weiterwürfeln")
        else:
            print("Dritter Wurf: Wähle eine offene Kombination.")
        choice = get_input( "Kombination a bis o wählen: "  )
        if choice is None:
            return None
        choice = choice.strip().lower()
        if choice == "w":
            if throw_number < 3:
                return "weiter"
            print("Nach dem dritten Wurf kannst du nicht weiterwürfeln.")
        else:
            successful = record_category(scorecard, dice, choice )
            if successful:
                return "eingetragen"