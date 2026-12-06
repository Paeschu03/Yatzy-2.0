import result_calculation_logic.game_labels as labels

#-------------------------VALIDIERUNG---------------------------------#
def is_valid_dice(dice):
    ''' Erstellt von Dilara
    Prüft, ob die Würfel gültig sind (genau 5 Zahlen von 1 bis 6).
    Gibt True oder False zurück. '''

    if not isinstance(dice, list) or len(dice) != 5:
        return False
    for value in dice:
        if not isinstance(value, int) or value < 1 or value > 6:
            return False
    return True

#-------------------------PUNKTE BERECHNUNG---------------------------------#
def calculate_points(category, dice):
    ''' Erstellt von Dilara
    Berechnet die Punkte für eine Kombination.
    category: Name der Kombination aus game_labels (z.B. labels.FULL_HOUSE)
    dice: Liste mit 5 Würfeln, z.B. [3, 3, 3, 4, 5]
    Gibt die Punkte als Zahl zurück (0, wenn die Kombination nicht passt). '''

    # Validierung: ungültige Würfel sollen nicht still falsche Punkte geben
    if not is_valid_dice(dice):
        raise ValueError(f"Ungültige Würfel: {dice} (erwartet: 5 Zahlen von 1 bis 6)")

    # Einser bis Sechser: Anzahl Würfel mit dieser Zahl mal die Zahl
    # Beispiel: [3, 3, 3, 2, 5] bei Dreier = 3 x 3 = 9 Punkte
    if category in labels.NUMBERS:
        number = labels.NUMBERS[category]
        points = dice.count(number) * number
        return points

    elif category == labels.ONE_PAIR:
        points = 0
        for number in range(1, 7):
            if dice.count(number) >= 2:
                points = number * 2
        return points
    
    elif category == labels.TWO_PAIRS:
        pairs = []
        for number in range(1, 7):
            if dice.count(number) >= 2:
                pairs.append(number)
        if len(pairs) == 2:
            return sum(pairs) * 2
        return 0
    
    elif category == labels.THREE_OF_A_KIND:
        for number in range(1, 7):
            if dice.count(number) >= 3:
                return number * 3
        return 0

    elif category == labels.FOUR_OF_A_KIND:
        for number in range(1, 7):
            if dice.count(number) >= 4:
                return number * 4
        return 0

    # Kleine Strasse: genau 1-2-3-4-5 = immer 15 Punkte
    # sorted() sortiert die Würfel, damit die Reihenfolge egal ist
    elif category == labels.SMALL_STRAIGHT:
        if sorted(dice) == [1, 2, 3, 4, 5]:
            return 15
        return 0

    elif category == labels.LARGE_STRAIGHT:
        if sorted(dice) == [2, 3, 4, 5, 6]:
            return 20
        return 0

    # Full House: ein Drilling und ein Paar mit verschiedenen Zahlen
    # Punkte = Summe aller Würfel, z.B. [2, 2, 5, 5, 5] = 19 Punkte
    # Fünf gleiche Würfel sind kein Full House (count ist dann 5, nicht 2 oder 3)
    elif category == labels.FULL_HOUSE:
        pair = False
        triple = False
        for number in range(1, 7):
            if dice.count(number) == 2:
                pair = True
            if dice.count(number) == 3:
                triple = True
        if pair and triple:
            return sum(dice)

        return 0

    # Chance: passt immer, Punkte = Summe aller Würfel
    elif category == labels.CHANCE:
        return sum(dice)

    # Yatzy: alle Würfel gleich = 50 Punkte
    elif category == labels.YATZY:
        if dice.count(dice[0]) == 5:
            return 50
        return 0

    # Unbekannte Kombination: keine Punkte
    return 0


#-------------------------ZUM TESTEN---------------------------------#
# Starten im Terminal (im Ordner Yatzy-2.0): python -m result_calculation_logic.scoring
if __name__ == "__main__":
    # Normale Fälle
    print(calculate_points(labels.THREES, [3, 3, 3, 2, 5]))  # Erwartet: 9
    print(calculate_points(labels.TWO_PAIRS, [2, 2, 5, 5, 3]))  # Erwartet: 14
    print(calculate_points(labels.FULL_HOUSE, [2, 2, 5, 5, 5]))  # Erwartet: 19
    print(calculate_points(labels.SMALL_STRAIGHT, [1, 2, 3, 4, 5]))  # Erwartet: 15
    print(calculate_points(labels.SMALL_STRAIGHT, [1, 1, 1, 1, 1]))  # Erwartet: 0
    print(calculate_points(labels.LARGE_STRAIGHT, [2, 3, 4, 5, 6]))  # Erwartet: 20
    print(calculate_points(labels.CHANCE, [1, 2, 3, 4, 5]))  # Erwartet: 15
    print(calculate_points(labels.YATZY, [5, 5, 5, 5, 5]))  # Erwartet: 50