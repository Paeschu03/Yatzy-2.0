import csv
import os
from statistics import mean

STATS_FILE = "data/player_stats.csv"

def check_if_statsfile_exists():
    '''Erstellt von Anna'''
    if not os.path.exists(STATS_FILE):
        with open(STATS_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["username", "total_points"])


def save_scores_for_stats(username, total_points):
    '''Erstellt von Anna'''
    check_if_statsfile_exists()

    with open(STATS_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([username, total_points])


def calculate_player_stats(username):
    '''Erstellt von Anna'''
    check_if_statsfile_exists()
    stats = {                   # Hier brauche ich einen dict, damit ich die Werte nicht einzeln auswerten muss
        "username": username,
        "total_points": 0,
        "games_played": 0,
        "highest_score": 0,
        "lowest_score": 0,
        "average_score": 0
    }


    with open(STATS_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        user_scores = []
        for row in reader:
            if row[0] == username:
                user_scores.append(int(row[1]))

        if user_scores:
            stats["total_points"] = sum(user_scores)
            stats["games_played"] = len(user_scores)
            stats["highest_score"] = max(user_scores)
            stats["lowest_score"] = min(user_scores)
            stats["average_score"] = mean(user_scores)

    return stats


def show_stats(username):
    '''Erstellt von Anna'''
    stats = calculate_player_stats(username)

    if stats["games_played"] == 0:
        print("\033[H\033[2J\033[3J", end="")
        print("Du hast noch kein Spiel gespielt.")
    else:
        print("\033[H\033[2J\033[3J", end="")
        print(f"\nStatistik für {username}:")
        print(f"- Anzahl der Spiele: {stats['games_played']}")
        print(f"- Gesamtpunktzahl: {stats['total_points']}")
        print(f"- Höchste Punktzahl: {stats['highest_score']}")
        print(f"- Niedrigste Punktzahl: {stats['lowest_score']}")
        print(f"- Durchschnitt: {(stats['average_score']):.0f}")

    input("\n[Enter drücken, um zurück zur Startausgabe zu kommen]")
