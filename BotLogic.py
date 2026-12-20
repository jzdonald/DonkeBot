from discord.ext import commands
import discord
from dotenv import load_dotenv
import os
from datetime import datetime
from enum import Enum
import time
import random

class BotLogic():
    DEFAULT_TIMEOUT=5*60
    MAX_TIMEOUT=360*60 # max timeout of 6 hours
    MAX_ROLL_INTERVAL=180*60
    
    class JoinFrequency(int):
        LOW = 5
        MID = 10
        HIGH = 20
        VERY_HIGH=32
    # class to keep track of intervals and cooldowns regarding the bot
    
    # ---- private properties ----
    # interval in seconds to join
    _join_interval = 30
    _last_bot_join = 0
    def __init__(self, join_timeout=DEFAULT_TIMEOUT):
        self._join_interval = join_timeout
        self._frequency = self.JoinFrequency.VERY_HIGH
    def isAllowed(self):
        # will check if the play timeout of the bot is over
        current_time = time.time()
        
        if ((current_time - self._last_bot_join) > self._join_interval):
            # reset timer
            #
            #self._last_bot_join = 0
            return True
        else:
            return False
    def setLastJoinTimestampNow(self):
        # will save the timestamp the bot last played an audio
        # will run every time bot plays audio
        self._last_bot_join = time.time()
    def setJoinInterval(self, minutes):
        self._join_interval = minutes * 60
    def getJoinInterval(self):
        return (self._join_interval * 60)
    def timeTillAllowed(self):
        # calculate passed time between current time and _last_bot_join
        
        # get current time
        current_time = time.time()
        
        # calculate time difference between now and last bot join
        d = self._calc_epoch_diff_to_minutes(current_time, self._last_bot_join)
        
        out = None
        # if timedelta is higher than our interval
        if d >= self._join_interval:
            # bot is allowed to join again 
            out = 0
        else:
            out = self._join_interval -  d 
            
        return self._epochToReadable(out)
        
    # random join frequency calculation stuff
    def _calculate_roll_factor(self):
        return 1/random.randrange(1,self._frequency) 
        
    # will return new time span the bot will join after
    def roll(self):
        
        # get max minutes to wait till random join in minutes
        max_roll = self.MAX_ROLL_INTERVAL / 60
        result = int((self._calculate_roll_factor() * max_roll)) 
        #return (self._calculate_roll_factor() * max_roll)
        
        self._join_interval = result * 60 # convert back to seconds 
        
        return result
    def changeFrequency(self, f: JoinFrequency):
        # Change Bot Join frequency to one of these three:
        # frequent - (1/17)*MAX_ROLL_INTERVAL
        # mid_rare - (1/9)*MAX_ROLL_INTERVAL
        # very_rare - (1/4)*MAX_ROLL_INTERVAL
        self._frequency = f
        pass
        
    # format and helper functions
    def _epochToReadable(self, epoch):
        # converts epoch timestamp into human readable format
        # TODO: fix that it always display one hour too much
        return datetime.fromtimestamp(epoch).strftime('%H hours %M minutes %S seconds')
    def _calc_epoch_diff_to_minutes(self, epoch_1, epoch_2):
        return int(datetime.fromtimestamp(abs(epoch_1 - epoch_2)).strftime('%M'))
