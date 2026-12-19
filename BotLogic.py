from discord.ext import commands
import discord
from dotenv import load_dotenv
import os
from datetime import datetime
import time
import random

class BotLogic():
    DEFAULT_TIMEOUT=5*60
    MAX_TIMEOUT=360*60 # max timeout of 6 hours
    MAX_ROLL_INTERVAL=180*60
    # class to keep track of intervals and cooldowns regarding the bot
    
    # ---- private properties ----
    # interval in seconds to join
    _cooldown = 30
    _last_timestamp = 0
    def __init__(self, join_timeout=DEFAULT_TIMEOUT):
        #self._myIntents = discord.Intents.default()
        #self._myIntents.message_content = True
        #self._command_prefix ="."
        
        #load_dotenv()
        #self._token = os.getenv('DISCORD_TOKEN')

        #super().__init__(command_prefix=self._command_prefix, intents=self._myIntents)
        self._cooldown = join_timeout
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
    def getCooldown(self):
        return (self._cooldown * 60)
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
        
    def _calculate_roll_factor(self):
        # create three types of random factors to calculate amount of time till bot will join randomly
        r_factor_mid_rare = 1/random.randrange(1,9)
        r_factor_frequent = 1/random.randrange(1,17)
        r_factor_very_rare = 1/random.randrange(1,3)
        
        # put factors into list with different weight
        factors = (r_factor_mid_rare, r_factor_mid_rare, r_factor_mid_rare, r_factor_mid_rare, 
                    r_factor_frequent, r_factor_frequent, r_factor_frequent, r_factor_frequent
                    r_factor_very_rare)
         
        # pick random and return
        return random.choice(factors) 
        
    # will return new time span the bot will join after
    def roll(self):
        
        # get max minutes to wait till random join in minutes
        max_roll = self.MAX_ROLL_INTERVAL / 60
        result = int((self._calculate_roll_factor() * max_roll)) 
        #return (self._calculate_roll_factor() * max_roll)
        
        self._cooldown = result * 60 # convert back to seconds 
        
        return result
