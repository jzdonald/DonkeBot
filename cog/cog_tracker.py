from discord.ext import commands
import discord
from typing import Optional
class Tracker(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        # e.g. {"example_guild_id_1":[],
        #         "example_guild_id_2:[],
        #       ...
        #      }
        self._active_channels = {}
    # bot will focus on the most active channel
    @commands.Cog.listener()
    async def on_voice_state_update(self, member, before, after):
        # get guild of member
        guild_id = member.guild.id
        
        # check if user is from untracked server
        if not self._guild_exists(guild_id):
            # add guild to _active_channels and return
            self._active_channels[guild_id]=[]
            if self._channel_joined(before, after):
                # add after to dict
            if self._channel_switched(before, after):
                # check before, and after channel
        else:
            # server is already tracked so now proceed
            if self._channel_left(before, after):
                # user left a channel 
                # check if the channel is empty now
                # if so remove channel from self._active_channels
            if self._channel_switched(before, after):
                # check if before channel is still full
                # remove from _active_channels if not
                
                # add after channel to _active_channels
            if self._channel_joined(before, after):
                # user joined a new channel and wasn't on one beforeahand
                # channel must be active now, so add it to _active_channels
            
    def pickRandomActiveChannel(self, guild_id) -> Optional(discord.VoiceChannel):
        #get active channels ._active_channels[guild_id]
        return None if not self._active_channels[guild_id] else random.choice(self._active_channels[guild_id])
    def _channel_already_tracked(self, guild_id, channel: discord.VoiceChannel):
        pass
    def _guild_exists(self, guild):
        return guild in self._active_channels.keys()
    def _channel_changed(self, before, after):
        return before && after
    def _channel_left(self, before, after):
        return True if before and not after else False
    def _channel_joined(self, before, after):
        return True if not before and after else False
async def setup(bot):
    #bot.add_command(super_command)    
    await bot.add_cog(Tracker(bot))


