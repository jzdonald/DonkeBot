# How to install
1. clone repository ′git clone ...′
2. cd into repo
3. Setup venv
	```
	python -m venv ./venv
	```
<br>
	```
	source venv/bin/activate
	```
<br>
3. Install [discord.py modules](https://discordpy.readthedocs.io/en/latest/intro.html)
	```
	python3 -m pip install -U discord.py[voice]
	```
<br>
4. Install needed packages on your system
    libffi
    libnacl
    python3-dev
<br>
Example for fedora: 
<br>

	```
	sudo dnf install libffi libnacl python3-dev
	```
<br>
Example for debian distros:
<br>

	```
	sudo apt-get install libffi libnacl python3-dev
	```
<br>
5. download and install ffmpeg https://ffmpeg.org/download.html
<br>
6. make sure it's in the system PATH
<br>
7. set DISCORD_TOKEN=YOUR_TOKEN inside .env.example; also rename .env.example to .env
<br>
8. run bot with 
	```
	python3 DonkeyBot.py
	```
<br>
9. You can get the original MonkeBot sound from https://www.youtube.com/watch?v=MCnNvcozNGI
<br>

# Note
- bot only works for one server at a time atm, may fix this in the future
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

