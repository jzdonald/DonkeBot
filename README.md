# How to install
1. clone repository ′git clone ...′
2. create .venv ′′
3. get discord.py module ′′
4. download ffmpeg https://ffmpeg.org/download.html
5. create .env with discord token ′echo DISCORD_TOKEN=\"YOUR_TOKEN\" > .env′
6. add ′print(message.guild.id)′ to ′on_message′, run bot once, let someone type a message into a channel the bot is on, and then save the guild_id that is pasted into the terminal the bot process runs in, inside .env as GUILD_ID=YOUR_GUILD_ID
7. run bot with `python3 main.py`
8. You can get the original MonkeBot sound from https://www.youtube.com/watch?v=MCnNvcozNGI



# TODO and problems
- remove hard coded token from commit history
- Revision Python3 OOP, naming conventions and folder structure
- Add CustomBot Template Class https://fallendeity.github.io/discord.py-masterclass/creating-a-bot/#making-an-advanced-bot
- https://fallendeity.github.io/discord.py-masterclass/slash-commands/ 
- sync / CMS: https://stackoverflow.com/questions/74958199/python-discord-py-slash-command-doesnt-show-up-in-server
- /play command does not appear on server
- how do guild_id work and how to properly sync slash commands?
- check https://youtu.be/QnvvEGfgXHI?si=RScsIghyEJd8X-MV&t=2985 tutorial again
- make bot work without guild_id being hardcoded
