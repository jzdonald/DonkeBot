# Phase 0 - VC beitreten
	0. Slash Command joinDbg hinzufügen bei dem Bot einem Voice Channel der als Argument angegeben ist joined 
	1. Der Bot kann einem Voice Channel beitreten
	2. Der Bot kann in dem Voice Channel einen Sound von der Festplatte abspielen
	3. Nach dem abspielen des sounds verlässt der Bot den VC automatisch
	4. erstelle Methode/Event "troll()", die 1-3. ausführt

# Phase 1 - VC mit Bedingungen
	1. Der Bot tritt nur einem belegten VC bei
	2. Der Bot tritt einem belegten VC nur bei, wenn er in den
		letzten 5 Minuten noch nicht im Channel war

# Phase 2 - Weitere Slash Commands
	1. /setCooldown x [minutes] - wartezeit für bot einstellen
		if set to 5, bot will always wait 5 minutes between joining
		again
		(limit to 180m)
	2. /maxInterval x [minutes] - Definiere Obergrenze für P3.1 
# Phase 3 - Randomize
	1. wenn cooldown abgelaufen
		wähle zufällige Zahl zwischen 1 und maxInterval
		warte ergebnis ab und führe "troll()" aus



.
.
.


# Phase X - Auf Git veröffentlichen
	(noch keine Ahnung wie man das umsetzt, nur so eine Idee)
	1. setup script, welches dependencies installiert
	2. nutzer muss dc token angeben
	3. berechtigungen auflisten
	...
	


# Links & Tutorials:
- https://discordpy.readthedocs.io/en/stable/ext/tasks/index.html
- https://www.youtube.com/watch?v=YD_N6Ffoojw
- https://www.youtube.com/watch?v=QnvvEGfgXH
