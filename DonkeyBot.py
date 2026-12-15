from discord.ext import commands
import discord
from dotenv import load_dotenv
import os
import time
class DonkeyBot(commands.Bot):
    # class to keep track of intervals and cooldowns regarding the bot
    
    # ---- private properties ----
    
    # interval in minutes to join
    _join_interval = 5*60
    _last_timestamp = 0
    def __init__(self):
        self._myIntents = discord.Intents.default()
        self._myIntents.message_content = True
        self._command_prefix ="."
        
        load_dotenv()
        self._token = os.getenv('DISCORD_TOKEN')

        super().__init__(command_prefix=self._command_prefix, intents=self._myIntents)
        
    def isAllowed(self):
        # will check if the play timeout of the bot is over
        current_time = time.time()
        
        if ((current_time - self._last_timestamp) > self._join_interval):
            # reset timer
            self._last_timestamp = 0
            return True
        else:
            return False
    def updateTimestamp(self):
        # will save the timestamp the bot last played an audio
        # will run every time bot plays audio
        self._last_timestamp = time.time()
    def changeJoinInterval(self, toMinutes):
        self._join_interval = toMinutes * 60
    def timeTillAllowed(self):
        d = self._last_timestamp-self._join_interval
        return d if d > 0 else 0 
        
        
        
    

    
