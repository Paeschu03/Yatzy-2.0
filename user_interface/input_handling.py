class BackToMenu(Exception):
    pass
def get_input(text):
    ''' Erstellt von Pia '''
    cancel = input(text)
    if cancel.strip().lower() == "x":
        raise BackToMenu
    return cancel

if __name__ == "__main__":
    print(get_input("Test: "))