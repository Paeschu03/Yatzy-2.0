# Yatzy-2.0
Projektarbeit Spiel Yatzy - Github Version 2.0

# Problem
Wer kennt es nicht, ein langer Tag bei der Arbeit oder in der Schule? Am Abend würde man am liebsten einfach abschalten. Was passt da besser dazu als ein lustiges Würfelspiel? Genau dieses Bedürfnis haben wir mit unserem Yatzy Programm gelöst!

# Szenario
Während viele Leute ihre Langeweile mit «Doomscrolling» probieren zu stillen, bieten wir mit unserem Yatzy-2.0 eine Alternative an, die nicht 
nur Spass macht, sondern auch das strategische Denken fördert. Spieler können das Programm jederzeit gratis aus unserem GitHub Repository herunterladen und ganz bequem auf ihrem Computer spielen.

---
# User Roles 
Beim Yatzy 2.0 gibt es nur die User Role des Benutzers. Der Benutzer kann das Spiel vollumfänglich kostenlos spielen. Der einzige Unterschied bei den Benutzern ist, dass gewisse ein Login besitzen und andere gelegentlich als Gast-Benutzer spielen. 
Jeder der möchte kann ohne Probleme ein Account erstellen. 

# Userstories
Kurze Bemerkung zu unseren Userstories, im Laufe des Programmierprojekts hat sich herausgestellt, dass unsere Aufteilung der Verantwortungen nicht ideal war. Gewisse Schritte im Projekt waren abhängig von anderen, was die Ausführung der Userstories, wie wir sie vereinbart haben, beinahe unmöglich machte. Deswegen haben wir die Funktionen mit den jeweiligen Namen versehen, damit nachvollziehbar ist, wer was gemacht hat. 

### Anna: 	Ich als neuer Spieler möchte beim Start des Programmes das Spiel ohne Login spielen können, so dass ich direkt losspielen kann.  
I.	Auf der Startausgabe gibt es die Möglichkeit «Als Gast spielen».  
II.	Nach der Auswahl «Als Gast spielen» startet direkt das Spiel.  
III.	Spiele als Gast werden in keiner Statistik gespeichert.

### Pascal: 	Ich als neuer Spieler möchte beim Start des Programmes ein Login erstellen können, so dass meine Daten in meine Statistik einfliessen.  
I.	Auf der Startausgabe gibt es die Möglichkeit «Account erstellen».  
II.	Nach der Auswahl «Account erstellen» kann der Benutzer seinen gewünschten Benutzernamen und sein Passwort eingeben.  
III.	Bei schon vorhandenen Benutzernamen kommt die Meldung «Benutzernamen schon vergeben».  
IV.	Bei der Meldung «Benutzernamen schon vergeben» wird der Spieler aufgefordert einen neuen Benutzernamen anzugeben.  
V.	Nach einem erfolgreichen Erstellen wird der Benutzer direkt zur Ausgabe eines eingeloggten Spielers geleitet. 

### Dilara: 	Ich als Spieler möchte mich beim Start des Programmes einloggen können, so dass ich meine Statistik anzeigen lassen kann.  
I.	Auf der Startausgabe gibt es die Möglichkeit «Einloggen».  
II.	Sobald ich mich für das Login entscheide, kann ich meinen Benutzernamen und mein Passwort eingeben. 
III.	Stimmen der Benutzernamen und das Passwort überein, so wird der Benutzer direkt zur Ausgabe eines eingeloggten Benutzers geleitet.  
IV.	Stimmen der Benutzernamen und das Passwort nicht überein, kommt eine Fehlermeldung und der Benutzer kann erneut probieren.  
V.	Der Benutzer kann das Login jederzeit abbrechen und wird auf die Startausgabe geleitet.  

### Anna: 	Ich als eingeloggter Spieler möchte meine Benutzerdaten anpassen können, so dass meine Daten immer aktuell sind.  
I.	Auf der Ausgabe eines eingeloggten Benutzers gibt es die Möglichkeit «Daten anpassen».  
II.	Nach der Auswahl «Daten anpassen» kann man das Passwort oder den Benutzernamen ändern.  
III.	Gibt es den neu gewünschten Benutzernamen schon, wird eine Fehlermeldung ausgegeben und der Spieler wird aufgefordert einen neuen Benutzernamen zu versuchen.  
IV.	Der Benutzer kann diese Änderung jederzeit verwerfen und wird zur Ausgabe eines eingeloggten Spielers weitergeleitet.  
V.	Gibt es den neu gewünschten Benutzernamen noch nicht, so wird dieser abgespeichert und eine Erfolgsmeldung wird angezeigt. 

### Pia: 	Ich als eingeloggter Spieler möchte mein Konto löschen können, so dass alle Spieldaten und Ergebnisse gelöscht werden.   
I.	Auf der Ausgabe eines eingeloggten Benutzers gibt es die Möglichkeit «Account löschen».  
II.	Nach der Auswahl «Account löschen» wird der Benutzer gefragt, ob er sich sicher ist.  
III.	Entscheidet sich der Benutzer mit «Ja», so wird der Account unwiderruflich gelöscht. Er kommt zur Startausgabe des Programmes. 
IV.	Entscheidet sich der Benutzer mit «Nein», so kommt er wieder zur Ausgabe eines eingeloggten Benutzers. 

### Pascal: 	Ich als Spieler möchte ein Tutorial zur Verfügung gestellt bekommen, so dass ich den Ablauf und die Regeln lernen kann.  
I.	Das Tutorial ist beim Start des Spiels als auch während dem Spiel aufrufbar.  
II.	Beim Start einer Gastrunde, wird der Spieler gefragt, ob er ein Tutorial absolvieren will.  
III.	Wird das Tutorial während einem laufenden Spiel geöffnet, kommt man nach Abschluss des Tutorials wieder zum eigentlichen Spiel zurück.  
IV.	Das Tutorial kann während der Laufzeit abgebrochen werden. 

### Pascal: 	Ich als eingeloggter Spieler möchte die aktuelle Runde abbrechen können, so dass die Daten nicht in meine Statistik einfliessen. 
I.	Während einer aktiven Runde gibt es die Möglichkein «Runde abbrechen».  
II.	Nach der Auswahl «Runde abbrechen» wird der Benutzer gefragt, ob er sich sicher ist.  
III.	Bestätigt er das mit «Ja», wird die Runde abgebrochen und wird nicht gespeichert.  
IV.	Bestätigt er das mit «Nein», wird die Runde normal weitergespielt. 

### Pia: 	Ich als eingeloggter Spieler möchte am Schluss einer Runde über die Speicherung entscheiden, so dass eine schlechte Runde meine Statistik nicht beeinflusst.  
I.	Nach dem letzten Spielzug wird das Ergebnis und die Gesamtpunktzahl angezeigt.  
II.	Der Spieler wird gefragt, ob er das Spiel speichern möchte.  
III.	Bestätigt er das mit «Ja», wird diese Runde in die Statistik gespeichert.  
IV.	Bestätigt er das mit «Nein», wird nichts gespeichert. 

### Anna: 	Ich als Spieler möchte pro Spielzug 3x Würfeln können, so dass die originalen Spielregeln eingehalten werden.  
I.	Pro Spielzug darf der Spieler maximal 3x würfeln.  
II.	Es werden jeweils 5 Würfel mit dem Wert zwischen 1 – 6 angezeigt.  
III.	Der Spieler entscheidet, welche Würfel nochmals gewürfelt werden.  
IV.	Nach dem 3ten Wurf wird automatisch die momentane Kombinationsstatistik angezeigt. 

### Pia: 	Ich als Spieler möchte nach den ersten beiden Würfen entscheiden welche Würfel nicht neu gewürfelt werden, so dass die originalen Spielregeln eingehalten werden.  
I.	Der Spieler entscheidet, welche Würfel nochmals gewürfelt werden.  
II.	Nach dem 3. Wurf wird automatisch die momentane Kombinationsstatistik angezeigt.  

### Dilara: 	Ich als Spieler möchte nach dem 1., 2. und 3. Wurf eine Übersicht der offenen und belegten Kombinationen haben, so dass ich mich für die beste Option entscheiden kann.  
I.	Nach dem 3. Wurf wird automatisch die aktuelle Übersicht aller offenen und belegten Kombinationen angezeigt.  
II.	Der Spieler kann sich während dem 1., 2. oder 3. Wurfvorgang für eine gewünschte Kombination entscheiden. 
III.	Nach dem Entscheid kann der Spieler bei der aktualisierten Übersicht aller offenen und belegten Kombinationen die neue Runde starten.

### Dilara: 	Ich als Spieler möchte bei der Anzeige der offenen und belegten Kombinationen die Punktzahl angezeigt bekommen, so dass ich meinen aktuellen Spielstand kenne.  
I.	Bei jeder belegten Kombination steht die Punktzahl.  
II.	Die Punkte werden gemäss offiziellen Yatzy-Regeln gerechnet.  
III.	Die Gesamtpunktzahl wird angezeigt.  

---

# Vorgehen:
-	Startausgabe mit vier Verschiedenen Möglichkeiten
    A.	Als Gast spielen 
    B.	Account erstellen
    C.	Einloggen
    D.	Spiel schliessen
-	Als Gast spiele -> Frage ob Tutorial ja/nein
-	Tutorial ja -> Tutorial wird durchgespielt und Rückkehr zur Startausgabe
-	Tutorial nein -> Spiel startet
-	Account erstellen -> Benutzername und Passwort eingeben (Speicherung in userdata.csv) und Rückkehr zur Startausgabe
-	Einloggen -> Benutzername und Passwort eingeben (userdata.csv wird gelesen) weiter zu Menu
-	Spiel schliessen -> Spiel wird geschlossen
-	Menu mit 6 verschiedenen Möglichkeiten
    A. Spiel starten
    B. Benutzername und Passwort ändern
    C. Statistik anzeigen
    D. Tutorial
    E. Account löschen
    F. Spiel beenden
-   Spiel starten -> Spiel startet und Abfrage ob Gesamtpunktzahl gespeichert werden soll (wenn ja Speicherung in player_stats.csv) dann      Startausgabe
-   Benutzername und Passwort ändern -> Login Daten werden geändert (in userdata.csv überschrieben) Rückkehr zur Startausgabe
-   Statistik anzeigen -> Daten aus player_stats.csv werden gelesen und zu einer Statistik zusammengestellt, danach Startausgabe
-   Account löschen -> Eingabe der Login Daten und Abfrage ob Account wirklich gelöscht werden soll (Daten aus userdata.csv gelöscht), dann Startausgabe
-   Spiel beenden -> Das Spiel wird komplett geschlossen 

---

# Input
Spieler können wie folgt mit dem Spiel interagieren:
-   Tutorial spielen
-   Account erstellen und löschen
-   Login Daten bearbeiten
-   Beliebige Würfel im Spiel auswählen
-   Gewünschte Kombination auswählen
-   Erzielte Punkte speichern

---

# Datenvalidation

The application validates all user input to ensure data integrity and a smooth user experience. This is implemented in `main-invoice.py` as follows:

- **Menu selection:** When the user enters a pizza number, the program checks if the input is a digit and within the valid menu range:
	```python
	if not choice.isdigit() or not (1 <= int(choice) <= len(menu)):
			print("⚠️ Invalid choice.")
			continue
	```
	This ensures only valid menu items can be ordered.

- **Quantity input:** After a pizza is selected, the program asks for the quantity until a whole number of at least 1 is entered:
	```python
	if not quantity.isdigit() or int(quantity) < 1:
			print("⚠️ Invalid quantity.")
			continue
	```
	This rejects `0`, negative numbers, decimal numbers, and text.

- **Menu file validation:** When reading the menu file, the program checks for valid price values and skips invalid lines:
	```python
	try:
			menu.append({"name": name, "size": size, "price": float(price)})
	except ValueError:
			print(f"⚠️ Skipping invalid line: {line.strip()}")
	```

- **Main menu options:** The main menu checks for valid options and handles invalid choices gracefully:
	```python
	else:
			print("⚠️ Invalid choice.")
	```

These checks prevent crashes and guide the user to provide correct input, matching the validation requirements described in the project guidelines.

---

### 3. File Processing

The application reads and writes data using files:

- **Input file:** `menu.txt` — Contains the pizza menu, one item per line in the format `PizzaName;Size;Price`.
	- Example:
		```
		Margherita;Medium;12.50
		Salami;Large;15.00
		Funghi;Small;9.00
		```
	- The application reads this file at startup to display available pizzas.

- **Output file:** `invoice_001.txt` (and similar) — Generated when an order is completed. Contains a summary of the order, including items, quantities, prices, discounts, and totals.
	- Example:
		```
		🍕 PIZZA RP INVOICE
		---------------------
		3x Diavola (Large) - CHF 52.50
		---------------------
		Discount: 10% discount (-CHF 5.25)
		TOTAL: CHF 47.25
		```
		- The output file serves as a record for both the user and the pizzeria, ensuring accuracy and transparency.

---

# Technologie
- Python 3.14
- Environment: GitHub Codespaces

---

# Repository Struktur
Yatzy-2.0
├── main.py                  # Hauptprogramm und Startpunkt
├── data                     # Ordner mit den csv Dateien
├── data_model               # Modell der Würfel die im Spiel gebraucht werden
├── game_logics              # Das gesamte Spiel
├── result_calculation_logic # Die Punkte werden berechnet
├── user_interface           # Die Programmoberfläche
├── login.py                 # Die Login Funktion
├── user_management.py       # Login Daten werden erfasst und verwaltet      
└── README.md                # Projektbeschrieb

---

# Programm starten
1. Repository in **GitHub Codespaces** öffnen
2. Das **Terminal** öffnen
3. **main.py** öffnen
4. Run Python File

---

# Benutzte Libraries
- `os`: Verwendung für File und Path z.B. bei player_stats.csv
- `csv`: Verwendung für die userdata und player_stats Datei
- `statistics`: Verwendung für den Durchschnitt der player_stats.csv
- `random`: Für die zufälligen Würfel im Spiel

These libraries are part of the Python standard library, so no external installation is required. They were chosen for their simplicity and effectiveness in handling file management tasks in a console application.

---

# Team und Beteiligung
| Name       | Beteilgung                                   |
|------------|----------------------------------------------|
| Pia        | ...                                          |
| Dilara     | ...                                          |
| Pascal     | ...                                          |
| Anna       | Menu Funktionen, Statistik, Würfeldesign     |



