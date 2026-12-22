from discord.ext import commands, tasks
import discord
import asyncio
class COG_Joiner(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self._last_mamber = None
        self._members = {}
        
        
        
        #TODO: change to list and track multiple voice_channels
        self._active_channel: discord.VoiceChannel = None 
        
        self._voice_client: discord.VoiceClient = None

    # you can start the task when the cog is loaded        
    async def cog_load(self):
        
        # change task.loop interval to BotLogic _cooldown_interval
        self.join_task.change_interval(minutes=self.bot.getJoinInterval())
    def changeTaskInterval(self, arg_minutes):
        self.join_task.change_interval(minutes=arg_minutes)
    # you can stop the task when the cog is unloaded
    async def cog_unload(self):
        self.join_task.stop()
        
        
    
    @tasks.loop(minutes=5)    
    async def join_task(self):
        if self._active_channel:
            self.bot.logger.info(f"COG_Joiner: join_task() - I will join {self._active_channel} now")
            await self._donkey()
        else:
            self.bot.logger.info(f"COG_Joiner: join_task() - No active vc to join")
            
            
        # IMPORTANT - update bot so he will join in random amount of minutes next time
        
        self.setJoinInterval(self.bot.roll())
        
        self.bot.logger.info(f"COG_JOINER: self.bot.roll() - Bot will join next at {self.getNextJoin()}") 
    @join_task.before_loop
    async def before_join_task(self):
        pass
    @join_task.after_loop
    async def after_join_task(self):
        # IMPORTANT - update bot so he will join in random amount of minutes next time
        
        #self.join_task.change_interval(self.bot.roll())
        
        #self.bot.logger.info(f"COG_JOINER: self.bot.roll() - Bot will join next at {self.join_task.next_iteration}")
        pass
    def setJoinInterval(self, arg_minutes):
        self.join_task.change_interval(minutes=arg_minutes)
    def getNextJoin(self):
        return self.join_task.next_iteration # TODO wrong timezone
    # bot will focus on the most active channel
    @commands.Cog.listener()
    async def on_voice_state_update(self, member, before, after):
        # this code just watches the servers voice channel activity and saves the most active one in self._active_channel
    
        if after.channel == None: # user left vc
            # did the user leave our targeted vc?
            if before.channel == self._active_channel: # TODO: what happens if both are None?
                # is it now empty?
                if not before.channel.members:
                    self._active_channel = None
        elif after.channel and not before.channel: # user joined a vc
            # user joined a vc
            if self._active_channel == None:
                self._active_channel = member.voice.channel
        elif before.channel != after.channel: # user changed vc
            # member changed channel
            # check if one of those channels is now empty
            pass
    async def _donkey(self):
        # check if we have an active voice channel with people in it on this server
        if self._active_channel:
            # are we already connected?
            if not self._voice_client:
                # connect _active_channel
                await self.connect_specific()
            self.play_specific()
            
            # make sure to wait till the uh-uh is played to its end before leaving the channel
            while self._voice_client.is_playing():
                await asyncio.sleep(1)
            await self.disconnect_specific() 
    @commands.command() # TODO: add help
    async def vc_info(self,ctx):#, ctx: commands.Context):
        """get vc bot will join next"""
        if self._active_channel:
            return await ctx.send(f"Currently targeted voice channel is {self._active_channel} and has {len(self._active_channel.members)} member(s)")
        else:
            return await ctx.send("There are currently no active voice channels on this server")
            
            
    def canJoin(self):
        return True if self._active_channel else False
    async def connect_specific(self):#, ctx):
        self.bot.logger.info(f"Joining voice channel {self._active_channel}")
        if not self._voice_client:
            self._voice_client = await self._active_channel.connect()
    async def disconnect_specific(self):#, ctx):
        await self._voice_client.disconnect()
        self._voice_client = None
        self.bot.logger.info(f"Leaving voice channel {self._active_channel}")
    def play_specific(self, file: str="Monkebot_cut.wav", vol: float = 1.2):
        # check if we are connected to a voice channel atm?
        if not self._voice_client:
            self.bot.logger.error("COG_JOINER: play_specific() I am not connected to a voice channel!")
        source = discord.PCMVolumeTransformer(
            discord.FFmpegPCMAudio(
                f"./media/{file}",
                executable="ffmpeg"
            ),
            volume=vol)
        self._voice_client.play(source)
        self.bot.logger.info(f"COG_JOINER played {file} with volume {vol}")
async def setup(bot):
    #bot.add_command(super_command)    
    await bot.add_cog(COG_Joiner(bot))



