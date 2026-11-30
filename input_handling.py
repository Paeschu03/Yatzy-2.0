class BackToMenu(Exception):
    print("Du hast das Spiel abgebrochen. Zurück zum Startmenü")
    pass
def get_input(text):
    ''' Erstellt von Pia '''
    cancel = input(text)
    if cancel.strip().lower() == "x":
        raise BackToMenu
    return cancel

if __name__ == "__main__":
    print(get_input("Test: "))