from discord.ext import commands
import discord
from dotenv import load_dotenv
import os
from datetime import datetime
import time
DEFAULT_TIMEOUT=5*60
MAX_TIMEOUT=360*60 # max timeout of 6 hours
class DonkeyBot(commands.Bot):
    # class to keep track of intervals and cooldowns regarding the bot
    
    # ---- private properties ----
    # interval in seconds to join
    _cooldown = 30
    _last_timestamp = 0
    
    def __init__(self, join_timeout=DEFAULT_TIMEOUT):
        self._myIntents = discord.Intents.default()
        self._myIntents.message_content = True
        self._command_prefix ="."
        
        load_dotenv()
        self._token = os.getenv('DISCORD_TOKEN')

        super().__init__(command_prefix=self._command_prefix, intents=self._myIntents)
        
    def isAllowed(self):
        # will check if the play timeout of the bot is over
        current_time = time.time()
        
        if ((current_time - self._last_timestamp) > self._cooldown):
            # reset timer
            self._last_timestamp = 0
            return True
        else:
            return False
    def updateTimestamp(self):
        # will save the timestamp the bot last played an audio
        # will run every time bot plays audio
        self._last_timestamp = time.time()
    def changeCooldownInterval(self, minutes):
        self._cooldown = minutes * 60
    def timeTillAllowed(self):
        # if current time - the time the bot joined is more or equal than _cooldown
        # return 0
        # else return (time.time() - self._last_timestamp) in human readable format
        
        # return timeout interval - [(last_timestamp bot joined vc) - (current_time)]
        current_time = time.time()
        
        d = current_time - self._last_timestamp
        out = None
        if d >= self._cooldown:
            # bot is ready we dont need to calculate time left
            out = 0
        else:
            out = self._cooldown -  d 
            
        return self._epochToReadable(out)
    def _epochToReadable(self, epoch):
        # converts epoch timestamp into human readable format
        # TODO: fix that it always display one hour too much
        return datetime.fromtimestamp(epoch).strftime('%H hours %M minutes %S seconds')
        
    def roll(self):
        # if bot is allowed to join
        # 
        
    

    
