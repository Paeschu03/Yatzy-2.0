from statistics import mean
import menus
import csv
import os

#-------------------------DIE GAMESTATISTIK BEI EINGELOGGTEN SPIELERN WIRD ANGEZEIGT-------------------------#
# Ich muss noch zwei Zeilen Code einfügen, damit die Statistik funktioniert. Wo genau wird das Spiel momentan beendet?

#total_points = calculate_total(scorecard) Berechnet die Gesamtpunkte aus der Scorecard
#save_scores_for_stats(username, total_points) Speichert die Punkte

stats_file = 'stats.csv'
def check_if_stats_exists(username, total_points):
    '''Erstellt von Anna'''
    if not os.path.exists(stats_file):
        with open('stats.csv', 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter('stats.csv')
            writer.writerow({'username' : username, 'total_points' : total_points})
            return
   
def save_scores_for_stats(username, total_points):
    '''Erstellt von Anna'''
    total_points = int(row['total_points'])
    check_if_stats_exists()
    with open('stats.csv', 'a', newline='', encoding='utf-8') as file: # Um die erzielten Punkte in eine csv Datei zu laden
        fieldnames = ['username', 'total_points']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writerow({'username' : username, 'total_points' : total_points})

def calculate_stats(username):
    '''Erstellt von Anna'''
    check_if_stats_exists()
    scores_for_stats = []
    played_rounds = 0  
    with open('stats.csv', 'r', newline='', encoding='utf-8') as file: # Um die Punkte aus der csv Datei zu lesen
        reader = csv.DictReader(file)
        for row in reader:
            if row['username'] == username:
                scores_for_stats.append(int(row['total_points']))
                played_rounds += 1

    if played_rounds == 0:
        print("Du hast noch kein Spiel gespielt.")
        input("\n[Enter drücken, wenn du parat bist um zurück zum Menu zu kommen]")
        menus.show_account_menu()
              
    highest_score = max(scores_for_stats)
    lowest_score = min(scores_for_stats)
    average_score = mean(scores_for_stats)
    overall_score = sum(scores_for_stats)

    print(f"\nDeine Statistik sieht so aus:")
    print(f"- Anzahl der abgeschlossenen Spiele: {played_rounds}")
    print(f"- Höchste Punktzahl: {highest_score} Punkte")
    print(f"- Niedrigste Punktzahl: {lowest_score} Punkte")
    print(f"- Durchschnitt: {average_score:.0f} Punkte")
    print(f"- Gesamtpunktzahl aller Spiele: {overall_score} Punkte")
    input("\n[Enter drücken, wenn du parat bist um zurück zum Menu zu kommen]")
    menus.show_account_menu()
