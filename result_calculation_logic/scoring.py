def calculate_points(category, dice):
    ''' Erstellt von Dilara 
    Berechnet die Punkte für Kombinationen.
    category: Name der Kombination (z.B. "Einser", "Zweier", "Drilling", etc.)
    dice: Liste mit 5 Würfeln z.B. (3, 3, 3, 4, 5)
    Gibt die Punkte als Zahl zurück. (0, wenn die Kombination nicht erfüllt ist)'''
   
    # Oberer Teil: Name der Kombination -> die Zahl, die gezählt werden soll (z.B. "Einser" -> 1, "Zweier" -> 2, etc.)
    numbers = { "Einser": 1, "Zweier": 2, "Dreier": 3, "Vierer": 4, "Fünfer": 5, "Sechser": 6 }

    # Einser bis Sechser: Anzahl Würfel mit dieser Zahl mal die Zahl
    # Beispiel: [3, 3, 3, 2, 5] bei Dreier = 3 x 3 = 9 Punkte
    if category in numbers:
        number = numbers[category]
        points = dice.count(number) * number
        return points

    elif category == "Ein Paar":
        points = 0
        for number in range(1, 7):
            if dice.count(number) >= 2:
                points = number * 2
        return points
    
    elif category == "Zwei Paare":
        pairs = []
        for number in range(1, 7):
            if dice.count(number) >= 2:
                pairs.append(number)
        if len(pairs) == 2:
            return sum(pairs) * 2
        return 0
    
    elif category == "Drilling":
        for number in range(1, 7):
            if dice.count(number) >= 3:
                return number * 3
        return 0

    elif category == "Vierling":
        for number in range(1, 7):
            if dice.count(number) >= 4:
                return number * 4
        return 0

    # Kleine Strasse: genau 1-2-3-4-5 = immer 15 Punkte
    # sorted() sortiert die Würfel, damit die Reihenfolge egal ist
    elif category == "Kleine Strasse":
        if sorted(dice) == [1, 2, 3, 4, 5]:
            return 15
        return 0

    elif category == "Grosse Strasse":
        if sorted(dice) == [2, 3, 4, 5, 6]:
            return 20
        return 0

    # Full House: ein Drilling und ein Paar mit verschiedenen Zahlen
    # Punkte = Summe aller Würfel, z.B. [2, 2, 5, 5, 5] = 19 Punkte
    # Fünf gleiche Würfel sind kein Full House (count ist dann 5, nicht 2 oder 3)
    elif category == "Full House":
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
    elif category == "Chance":
        return sum(dice)

    # Yatzy: alle Würfel gleich = 50 Punkte
    elif category == "Yatzy":
        if dice.count(dice[0]) == 5:
            return 50
        return 0

    # Unbekannte Kombination: keine Punkte
    return 0


#-------------------------ZUM TESTEN---------------------------------#
if __name__ == "__main__":
    print(calculate_points("Dreier", [3, 3, 3, 2, 5]))  # Erwartet: 9
    print(calculate_points("Zwei Paare", [2, 2, 5, 5, 3]))  # Erwartet: 14
    print(calculate_points("Full House", [2, 2, 5, 5, 5]))  # Erwartet: 19
    print(calculate_points("Kleine Strasse", [1, 2, 3, 4, 5]))  # Erwartet: 15
    print(calculate_points("Kleine Strasse", [1, 1, 1, 1, 1]))  # Erwartet: 0
    print(calculate_points("Grosse Strasse", [2, 3, 4, 5, 6]))  # Erwartet: 20
    print(calculate_points("Chance", [1, 2, 3, 4, 5]))  # Erwartet: 15
    print(calculate_points("Yatzy", [5, 5, 5, 5, 5]))  # Erwartet: 50