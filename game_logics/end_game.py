from user_interface.input_handling import get_input 
import game_logics.game_stats as game_stats

def end_game(user, score):
    ''' Erstellt von Pia '''
    if user is None: 
        print("Als Gast wird deine Gesamtpunktzahl nicht gespeichert")
    else:
        answer = get_input("Möchtest du das Spiel speichern? Ja/Nein:")
        answer = answer.strip().lower()
        if answer == "ja":
            game_stats.save_scores_for_stats(user, score)
            print("Dein Spielstand wurde erfolgreich gespeichert.")
        else:
            print("Dein Spielstand wurde nicht gespeichert.")
    input("\n[Enter drücken, um zur Startausgabe zu gelangen]")
