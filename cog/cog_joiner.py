from discord.ext import commands, tasks
import discord
import asyncio
class COG_Joiner(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self._last_mamber = None
        self._members = {}
        
        
        
        #TODO: change to list and track multiple voice_channels
        self._active_vc = None 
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
        if self._active_vc:
            self.bot.logger.info(f"COG_Joiner: join_task() - I will join {self._active_vc} now")
            await self.donkey()
        else:
            self.bot.logger.info(f"COG_Joiner: join_task() - No active vc to join")
    # bot will focus on the most active channel
    @commands.Cog.listener()
    async def on_voice_state_update(self, member, before, after):
        if after.channel == None: # user left vc
            # did the user leave our targeted vc?
            if before.channel == self._active_vc: # TODO: what happens if both are None?
                # is it now empty?
                if not before.channel.members:
                    self._active_vc = None
        elif after.channel and not before.channel: # user joined a vc
            # user joined a vc
            if self._active_vc == None:
                self._active_vc = member.voice.channel
        elif before.channel != after.channel: # user changed vc
            # member changed channel
            # check if one of those channels is now empty
            pass
    async def _donkey(self, vc: discord.VoiceChannel):
        # TODO: load cog_vc and join specific voice channel, also check if this has to be async
        pass
    
    @commands.command()
    async def donkey(self,ctx: commands.Context):
        # get the cog needed to join vc
        cog = self.bot.get_cog("COG_VC")
    
        if self.bot.isAllowed():
            self.bot.updateTimestamp()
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

    @commands.command()
    async def vc_info(self, ctx: commands.Context):
        # give information about active voice channels
        if self._active_vc:
            return await ctx.send(f"Currently targeted voice channel is {self._active_vc} and has {len(self._active_vc.members)} member(s)")
        else:
            return await ctx.send("There are currently no active voice channels on this server")
            
        # join a specific voice channel by its instance
    @commands.command()
    async def connect_specific(self, vc: discord.VoiceClient):
        await self._active_vc.connect()
    # disconnect from specific voice channel by its instance
    @commands.command()
    async def disconnect_specific(self, vc: discord.VoiceClient):
        await self._voice.disconnect()
    # play a sound inside specific voice channel
    @commands.command()
    async def play_specific(self, file: str="Monkebot_cut.wav", vol: float = 1.2):
        if self._voice is None:
            return await ctx.send("I am not connected to a voice channel!")
        source = discord.PCMVolumeTransformer(
            discord.FFmpegPCMAudio(
                f"./media/{file}",
                executable="ffmpeg"
            ),
            volume=vol)
        ctx.voice_client.play(source)
        await ctx.send(f"Playing `{file}` :musical_note:")
async def setup(bot):
    #bot.add_command(super_command)    
    await bot.add_cog(COG_Joiner(bot))



