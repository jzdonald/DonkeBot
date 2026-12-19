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
        self.join_task.change_interval(minutes=self.bot.getCooldown())
        
        # start our task
        self.join_task.start() # TODO: Fix that this is run before the bot is logged into discord
    def changeTaskInterval(self, arg_minutes):
        self.join_task.change_interval(minutes=arg_minutes) # TODO maybe change this to be less spaghetti coded
    # you can stop the task when the cog is unloaded
    async def cog_unload(self):
        self.join_task.stop()
        
    @tasks.loop(minutes=5)    
    async def join_task(self):
        # TODO: fix .donkey command working after bot joined task 
        if self._active_channel:
            self.bot.logger.info(f"COG_Joiner: join_task() - I will join {self._active_channel} now")
            await self._donkey()
        else:
            self.bot.logger.info(f"COG_Joiner: join_task() - No active vc to join")
        
        # change interval for next bot join
        
        self.bot.roll()
        self.bot.logger.info(f"COG_JOINER: self.bot.roll() - Bot will join next in {self.bot.timeTillAllowed()} minutes")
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
        
    
    @commands.command()
    async def donkey(self,ctx: commands.Context):
        # get the cog needed to join vc
        cog = self.bot.get_cog("COG_VC")
    
        if self.bot.isAllowed():

            await cog.connect(ctx)
        else:
            return await ctx.send(f"I'm on a timeout, I've got {self.bot.timeTillAllowed()} seconds left to wait until I can annoy people again :(")
        
        source = discord.PCMVolumeTransformer(
            discord.FFmpegPCMAudio(
                f"./media/Monkebot_cut.wav",
                executable="ffmpeg"
            ),
            volume=1.3)
            
        await ctx.send(f"playing monkey sound ")
        ctx.voice_client.play(source)
        
        while ctx.voice_client.is_playing():
            await asyncio.sleep(1)
        await cog.disconnect(ctx)
        
        self.bot.updateTimestamp()

    @commands.command()
    async def vc_info(self,ctx):#, ctx: commands.Context):
        # give information about active voice channels
        if self._active_channel:
            return await ctx.send(f"Currently targeted voice channel is {self._active_channel} and has {len(self._active_channel.members)} member(s)")
        else:
            return await ctx.send("There are currently no active voice channels on this server")
            
    # join a specific voice channel by its instance
    #@commands.command()
    async def connect_specific(self):#, ctx):
        self.bot.logger.info(f"Joining voice channel {self._active_channel}")
        if not self._voice_client:
            self._voice_client = await self._active_channel.connect()
        
    # disconnect from specific voice channel by its instance
    #@commands.command()
    async def disconnect_specific(self):#, ctx):
        await self._voice_client.disconnect()
        self._voice_client = None
        self.bot.logger.info(f"Leaving voice channel {self._active_channel}")

    # play a sound inside specific voice channel
    #@commands.command()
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



