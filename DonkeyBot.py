from discord.ext import commands
import discord
from dotenv import load_dotenv
import os

class DonkeyBot(commands.Bot):
    # class to keep track of intervals and cooldowns regarding the bot
    
    # ---- private properties ----
    
    # interval in minutes to join
    self._join_interval = 5
    def __init__(self):
        self._myIntents = discord.Intents.default()
        self._myIntents.message_content = True
        self._command_prefix ="."
        
        load_dotenv()
        self._token = os.getenv('DISCORD_TOKEN')

        super().__init__(command_prefix=self._command_prefix, intents=self._myIntents)
        
    
    def isAllowed(self):
        # will check if the play timeout of the bot is over
        pass
    def justPlayed(self):
        # will save the timestamp the bot last played an audio
        pass
        
        
        
    

    
