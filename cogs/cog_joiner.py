# Code based on following snippet:
# Source - https://stackoverflow.com/a/68154602
# Posted by clubby789
# Retrieved 2026-12-17, License - CC BY-SA 4.0
"""
from discord.ext import tasks, commands

class Joiner(commands.Cog):
    def cog_unload(self):
        self.joiner.cancel()
    
    @tasks.loop(hours=1)
    async def joiner(self):
       channel = self.bot.get_channel(<id>)
       voice = await channel.connect()
       source = FFmpegPCMAudio('sound.mp3')
       player = voice.play(source)
"""
