# How to install
1. clone repository ′git clone ...′
2. cd into repo
3. Setup venv
    python -m venv ./venv
    source venv/bin/activate
3. Install [discord.py modules](https://discordpy.readthedocs.io/en/latest/intro.html)
    python3 -m pip install -U discord.py[voice]
4. Install needed packages on your system
    libffi
    libnacl
    python3-dev
Example for fedora: 
    sudo dnf install libffi libnacl python3-dev
Example for debian distros:
    sudo apt-get install libffi libnacl python3-dev
5. download and install ffmpeg https://ffmpeg.org/download.html
6. make sure it's in the system PATH
7. set DISCORD_TOKEN=YOUR_TOKEN inside .env.example; also rename .env.example to .env
7. run bot with `python3 DonkeyBot.py`
8. You can get the original MonkeBot sound from https://www.youtube.com/watch?v=MCnNvcozNGI

# Troubleshooting
## Audio playback
- if the bot can join a channel and has voice activity ( green ring around bot icon ) but there is no sound, you may have discord.py and davey packages that are buggy
- try to downgrade these packages and see if it works then
- these work on my system 
    davey            0.1.7
    discord.py       2.7.1
- you can downgrade with these commands
    pip install --force-reinstall -v "davey==0.1.7"
    pip install --force-reinstall -v "discord.py==2.7.1"

# Credit
## Discord.py tutorial websites
- https://discordpy.readthedocs.io
- https://fallendeity.github.io/discord.py-masterclass/
## Media
- [Monkey sound cut from yt video](https://www.youtube.com/watch?v=MCnNvcozNGI)

## else
- [Inspired by Monkebot](https://top.gg/de/bot/771124545544781824) which is made by "[Parmesan Linguine](https://top.gg/de/user/3598135412402094080)"
## use of AI
- duck.ai was used to understand the mechanics of discord.py better

# TODO and problems
- https://realpython.com/python-async-features/#writing-python-async-code-from-the-ground-up
- remove hard coded token from commit history
- Revision Python3 OOP, naming conventions and folder structure
- Add CustomBot Template Class https://fallendeity.github.io/discord.py-masterclass/creating-a-bot/#making-an-advanced-bot
- https://fallendeity.github.io/discord.py-masterclass/slash-commands/ 
- sync / CMS: https://stackoverflow.com/questions/74958199/python-discord-py-slash-command-doesnt-show-up-in-server
- check https://youtu.be/QnvvEGfgXHI?si=RScsIghyEJd8X-MV&t=2985 tutorial again

# Plan

## Phase 0 - VC beitreten
0. ~~Slash Command joinDbg hinzufügen bei dem Bot einem Voice Channel der als Argument angegeben ist 1. Der Bot kann einem Voice Channel beitreten~~
2. ~~Der Bot kann in dem Voice Channel einen Sound von der Festplatte abspielen~~
3. ~~Nach dem abspielen des sounds verlässt der Bot den VC automatisch~~
4. ~~erstelle Methode/Event "troll()", die 1-3. ausführt~~

## Phase 1 - VC mit Bedingungen
1. ~~Der Bot tritt nur einem belegten VC bei~~
2. ~~Der Bot tritt einem belegten VC nur bei, wenn er in den letzten 5 Minuten noch nicht im Channel war~~

## Phase 2 - Weitere Commands
1. /setCooldown x [minutes] - wartezeit für bot einstellen
	if set to 5, bot will always wait 5 minutes between joining
	again
	(limit to 180m)
2. /maxInterval x [minutes] - Definiere Obergrenze für P3.1 
## Phase 3 - Randomize
1. ~~wenn cooldown abgelaufen~~
~~	wähle zufällige Zahl zwischen 1 und maxInterval~~
~~	warte ergebnis ab und führe "troll()" aus ~~
## Phase 4 - Bot unabhängig von commands joinen lassen
- [Tasks tutorial verstehen](https://discordpy.readthedocs.io/en/stable/ext/tasks/index.html)
- [voice_state_update-Funktion?](https://stackoverflow.com/questions/73611318/discord-py-invoking-command-with-no-context) 	
- [API Reference:  discord.on_voice_state_update(member, before, after)](https://discordpy.readthedocs.io/en/latest/api.html#channels)
- cog: keep track of which users are in voice channels, only let bot join automatically 
## Phase 5 - Feinheiten
### Dateien aufräumen und Funktionen auslagern (cogs & OOP)
~~- lese ab wie lange der vc schon belegt ist, basierend darauf beeinflussen Join timeout ~~
~~- Funktionen in cogs auslagern~~ https://discordpy.readthedocs.io/en/stable/ext/commands/cogs.html
- fix bot joining indefinetely when hitting reroll
~~- fix timezone in .when command being wrong ~~
- create makefile or sth equivalent and add requirements.txt with list of needed packages with right versions e.g. davey
~~ - Zufallsgenerator für cooldown muss unvorhersehbarer werden: ~~
       ~~ return 1/random.randrange(1,self._frequency) ~~
       ~~ class JoinFrequency(int):~~
           ~~ LOW = 5  wird zu 1 bis 5~~
           ~~ MID = 10 wird zu 5bis 10 ~~
           ~~ HIGH = 20 wird zu 10 bis 20 ~~
           ~~ VERY_HIGH=32wird zu 20 bis 32~~
- pause automatic mode when there are no active voice channels atm
- change to list and track multiple voice_channels, try to track multiple active voice channels not only one?
- add startup commands for DonkeyBot.py e.g. audio file path, ffmpeg file path
- remove occurences of "Donkey" or "DonkeyFistus" inside the file
## Phase ?   - Allgemeine Klasse RandomVCBot
- erstelle allgemeine RandomVCBot Klasse, die einen Bot beschreibt der basierend auf vorher definierten timeouts vc joined
- ermögliche auch verwendung unterschiedlicher sounds die zufällig ausgewählt werden
-> Brezhnev Sound Bot 

## Phase X - Auf Git veröffentlichen
(noch keine Ahnung wie man das umsetzt, nur so eine Idee)
1. setup script, welches dependencies installiert
2. nutzer muss dc token angeben
3. berechtigungen auflisten
4. Bisherige Commits überprüfen ob kein TOKEN aus Versehen darin steht oder TOKEN deaktivieren
...
	


## Links & Tutorials:
- https://discordpy.readthedocs.io/en/stable/ext/tasks/index.html
- https://www.youtube.com/watch?v=YD_N6Ffoojw
- https://www.youtube.com/watch?v=QnvvEGfgXH
