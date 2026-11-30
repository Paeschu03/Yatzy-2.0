from input_handling import get_input 
import game_stats

def end_game(user, score):
    ''' Erstellt von Pia '''
    print(f"Du hast {score} Punkte erreicht.")
    if user is None: 
        print("Als Gast wird kein Spielstand gespeichert.")
    else:
        answer = get_input("Möchtest du das Spiel speichern? Ja/Nein:")
        answer = answer.strip().lower()
        if answer == "ja":
            game_stats.save_scores_for_stats(user, score)
            print("Dein Spielstand wurde erfolgreich gespeichert.")
        else:
            print("Dein Spielstand wurde nicht gespeichert.")
    input("\n[Enter drücken, um zum Startmenü zu gelangen]")
