from input_handling import get_input
from scoring import calculate_points
#import game

#-------------------------KOMBINATIONEN UND BUCHSTABEN---------------------------------#
CATEGORIES = ["Einser", "Zweier", "Dreier", "Vierer", "Fünfer","Sechser", "Ein Paar", "Zwei Paare","Drilling","Vierling","Kleine Strasse", "Grosse Strasse", "Full House","Chance", "Yatzy"]

LETTERS = ["a", "b", "c", "d", "e","f", "g", "h", "i", "j", "k", "l", "m", "n", "o"]

BONUS_LIMIT = 63
BONUS_POINTS = 50



def create_scorecard():
    scorecard = {}
    for category in CATEGORIES:
        scorecard[category] = None
    return scorecard

def calculate_upper_sum(scorecard):
    total = 0
    for category in CATEGORIES[:6]:  # Die ersten 6 Kombinationen sind die oberen Kategorien (Einser bis Sechser)
        if scorecard[category] is not None:
            total += scorecard[category]
    return total

def calculate_bonus(scorecard):
    if calculate_upper_sum(scorecard) >= BONUS_LIMIT:
        return BONUS_POINTS
    return 0

def calculate_total(scorecard):
    total = 0
    for category in CATEGORIES:
        if scorecard[category] is not None:
            total += scorecard[category]
    return total + calculate_bonus(scorecard)

def show_scorecard(scorecard,dice=None):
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

        # Nach den sechsern: Zwischensumme und Bonus anzeigen
        if category == "Sechser":
            print(" Summe oben:", calculate_upper_sum(scorecard), "Punkte (Bonus ab 63)")
            print(" Bonus:", calculate_bonus(scorecard), "Punkte")

    print("Gesamtpunktzahl:", calculate_total(scorecard), "Punkte")


def record_category(scorecard, dice, choice):
    for index in range(len(LETTERS)):
        if choice == LETTERS[index]:
            category = CATEGORIES[index]

            # Belegte Kombination dürfen nicht erneut gewählt werden
            if scorecard[category] is not None:
                print("Diese Kombination ist bereits belegt.")
                return False
            
            # Eine Kopie der Würfelwerte für diese Kategorie speichern.
            points = calculate_points(category, dice)
            scorecard[category] = points
            print("Du hast", category, "ausgewählt:", points, "Punkte")
            show_scorecard(scorecard)
            return True

    # Kein passender Buchstabe gefunden
    print("Bitte einen Buchstaben von a bis o eingeben.")
    return False

def select_category_after_roll(scorecard, dice, throw_number):
    print("Wurf", throw_number, "von 3")
    print("Deine Würfel:", dice)
    show_scorecard(scorecard)
    while True:
        if throw_number < 3:
            print("W = weiterwürfeln")
        else:
            print("Dritter Wurf: Wähle eine offene Kombination.")
        choice = get_input( "Kombination a bis o wählen (X = Startausgabe): "  )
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