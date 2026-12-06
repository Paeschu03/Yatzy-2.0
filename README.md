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

# Organisation
Wir haben uns persönlich, schriftlich und via Videokonferenzen ausgetauscht. Persönlich vor allem in der FHNW Olten, schriftlich via Whatsapp und Microsoft Teams hier auch die Videokonferenzen abgehalten. Im Schnitt alle 2 Wochen, teilweise häufiger. Manchmal nicht alle 4 Gruppenmitglieder zusammen. 

Prinzipiell wären das Verteilen und Übernehmen der Userstorys ein sehr hilfreicher Vorgang für ein solches Projekt gewesen. Leider mussten wir nach dem Erstellen und Abgeben der Userstorys feststellen, dass wir diese eher schlecht verteilt haben. Anstatt das jede/jeder eines der grösseren Themen wie das komplette Spiel, den Login Bereich, die Startausgabe etc. erarbeitet hätte, haben wir einzelne Tasks zugewiesen. Dies hat dazu geführt, dass wir vom Code der anderen extrem abhängig waren. Das Zusammenführen einzelner Teile und Funktionen war entsprechend aufwändig, unübersichtlich und nicht einheitlich. So entstanden Unterschiede bezüglich Zeit und Beitragsleistungen der einzelnen Teammitgliedern und einzelne Aufgaben mussten neu verteilt werden. Ein wirklich guter Lerneffekt konnten wir hieraus ziehen das eine gute Vorbereitung das A und O ist. 
Geholfen haben uns bei diesen Problemen auch die Projektbesprechungen mit Felix. Er konnte und wertvolle Tipps mitgeben wie z.B. das Erstellen von Ordnern, um Übersicht zu schaffen.

---

# Vorgehen:
-	Startausgabe mit vier Verschiedenen Möglichkeiten
    A.	Als Gast spielen 
    B.	Account erstellen
    C.	Einloggen
    D.	Spiel schliessen
-	Als Gast spielen -> Frage ob Tutorial ja/nein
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
-   Account erstellen, einloggen und löschen
-   Login Daten bearbeiten
-   Beliebige Würfel im Spiel auswählen
-   Gewünschte Kombination auswählen
-   Erzielte Punkte speichern

---

# Datenvalidation

In unserer Applikation gibt der Benutzer ausschliesslich Buchstaben für die Navigation des Programmes ein. Sobald der Benutzer einen Buchstaben eingibt, welcher im Menubaum nicht zur Option steht, wird der Benutzer darauf hingewiesen. Er kann anschliessend seine Eingabe nochmals tätigen oder mit 'x' die aktuelle Funktion abbrechen. 
Zusätzlich werden folgende Eingaben und Daten geprüft:

- **Login:** Benutzername und Passwort dürfen nicht leer sein. Stimmen sie nicht mit `userdata.csv` überein, erscheint eine Fehlermeldung und der Benutzer kann es erneut versuchen. Fehlt die Datei, wird der Fehler mit `try/except FileNotFoundError` abgefangen, damit das Programm nicht abstürzt.
- **Würfel:** Bevor Punkte berechnet werden, prüft `is_valid_dice()`, ob es genau 5 Würfel mit Werten von 1 bis 6 sind. Ist das nicht der Fall, wird ein `ValueError` ausgelöst.
- **Kombination wählen:** Eine bereits belegte Kombination kann nicht nochmals gewählt werden. Der Benutzer wird darauf hingewiesen und kann eine andere wählen.
---

# File Processing

Die Applikation liest und schreibt Daten in Files:

- **Input file:** `userdata.csv` — Enthält die Benutzernamen und die Passwörter der Accounts.
	- Beispiel:
		```
		Anna,1234
		Pia,Darmstadt77
		```
	- Die Applikation liest dieses File, sobald der Benutzer sich in seinen Account einloggen möchte.

- **Output file:** `player_stats.csv` — Ist die Speicherquelle für alle gespeicherten Spielrunden. Einen Account generiert mit einem abgeschlossenen Spiel ein weiteren Eintrag, mit gleichen Namen. Im Menubaum hat der Spieler die Option seine Statistik anzuzeigen. Dann werden seine Daten aus diesem File exportiert und im Terminal ausgegegeben.
	- Beispiel:
		```
		Statistik für anna:
		-Anzahl Spiele: 6
  		-Gesamtpunktzahl: 628
  		-Höchste Punktzahl: 191
  		-Niedrigste Punktzahl: 45
  		-Durchschnitt: 105
		```

---

# Technologie
- Python 3.14
- Environment: GitHub Codespaces

---


# Repository Struktur
```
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
```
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

Diese Libraries sind Bestandteil von der Python Standard-Library. Es sind aus diesem Grund keine externe Installationen nötig. 

---

# Team und Beteiligung
| Name       | Beteilgung                                   |
|------------|----------------------------------------------|
| Pia        | Spielablauf, Würfel festhalten, Spielende mit Speicherentscheid, Rückkehr mit "X"|
| Dilara     | Login, Punkteberechnung, Punkteübersicht, Validierung, Code-Umbenennung ins Englische |
| Pascal     | Tutorial, User Management, Erstentwurf login |
| Anna       | Menu Funktionen, Statistik, Würfeldesign     |



