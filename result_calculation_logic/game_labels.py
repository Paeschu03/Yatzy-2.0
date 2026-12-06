''' Erstellt von Dilara
Alle Namen der Kombinationen an einer Stelle.
Andere Dateien importieren sie von hier, statt die Namen als Text selbst zu schreiben
(keine "Magic Values": ändert sich ein Name, muss man ihn nur hier anpassen).
'''

#-------------------------OBERER TEIL-------------------------#
ONES = "Einser"
TWOS = "Zweier"
THREES = "Dreier"
FOURS = "Vierer"
FIVES = "Fünfer"
SIXES = "Sechser"

#-------------------------UNTERER TEIL-------------------------#
ONE_PAIR = "Ein Paar"
TWO_PAIRS = "Zwei Paare"
THREE_OF_A_KIND = "Drilling"
FOUR_OF_A_KIND = "Vierling"
SMALL_STRAIGHT = "Kleine Strasse"
LARGE_STRAIGHT = "Grosse Strasse"
FULL_HOUSE = "Full House"
CHANCE = "Chance"
YATZY = "Yatzy"

#-------------------------LISTEN FÜR DAS PUNKTEBLATT-------------------------#
# Reihenfolge der Kombinationen auf dem Punkteblatt
CATEGORIES = [ONES, TWOS, THREES, FOURS, FIVES, SIXES,
              ONE_PAIR, TWO_PAIRS, THREE_OF_A_KIND, FOUR_OF_A_KIND,
              SMALL_STRAIGHT, LARGE_STRAIGHT, FULL_HOUSE, CHANCE, YATZY]

# Buchstabe, mit dem der Spieler die Kombination auswählt (a = Einser, b = Zweier, ...)
LETTERS = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o"]

# Oberer Teil: welche Augenzahl gezählt wird
NUMBERS = {ONES: 1, TWOS: 2, THREES: 3, FOURS: 4, FIVES: 5, SIXES: 6}