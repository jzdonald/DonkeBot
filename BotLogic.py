from discord.ext import commands
import discord
from dotenv import load_dotenv
import os
from datetime import datetime, timedelta
from enum import Enum
import time
import random

class BotLogic():
    DEFAULT_TIMEOUT=5
    MAX_TIMEOUT=360 # max timeout of 6 hours
    MAX_ROLL_INTERVAL=180
    
    class JoinFrequency(int):
        LOW = 5
        MID = 10
        HIGH = 20
        VERY_HIGH=32
        ALL = (LOW, MID, HIGH, VERY_HIGH)
        
    def __init__(self, join_timeout=DEFAULT_TIMEOUT):
        self._join_interval = join_timeout
        self._frequency = self.JoinFrequency.VERY_HIGH
    def setJoinInterval(self, minutes):
        self._join_interval = minutes
    def getJoinInterval(self):
        return (self._join_interval)
 
    # will return new time span the bot will join after
    def roll(self):
        
        # get max minutes to wait till random join in minutes
        max_roll = self.MAX_ROLL_INTERVAL
        result = int((self._calculate_roll_factor() * max_roll)) 
        
        self._join_interval = result 
        # TODO: debug roll function, as it isnt all too random (mostly 12 minutes on HIGH Frequency)
        return self._join_interval
    def changeFrequency(self, f: JoinFrequency):
        # Change Bot Join frequency to one of these three:
        # frequent - (1/17)*MAX_ROLL_INTERVAL
        # mid_rare - (1/9)*MAX_ROLL_INTERVAL
        # very_rare - (1/4)*MAX_ROLL_INTERVAL
        self._frequency = f
        pass
    def randomizeFrequency(self):
        # also randomize the frequency so the bot join becomes less predictable
        pass
    # format and helper functions
    def _epochToReadable(self, epoch):
        # converts epoch timestamp into human readable format
        # TODO: fix that it always display one hour too much
        return datetime.fromtimestamp(epoch).strftime('%H hours %M minutes %S seconds')
    def _calc_epoch_diff_to_minutes(self, epoch_1, epoch_2):
        return int(datetime.fromtimestamp(abs(epoch_1 - epoch_2)).strftime('%M'))
       # random join frequency calculation stuff
    def _calculate_roll_factor(self):
        factors = [_ for _ in self.JoinFrequency.ALL]
        
        # choose how much probability for user chosen frequency will increase
        how_much = random.randrange(1,4)
        
        for _ in range(0,how_much):
            # get user chosen frequency and add it to factors so the probability of it being chosen increases
            factors.append(self._frequency) 
        
        return 1/random.randrange(1,random.choice(factors)) 
