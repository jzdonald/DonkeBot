from discord.ext import commands, tasks
import discord
import asyncio
class COG_Joiner(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    # you can start the task when the cog is loaded        
    async def cog_load(self):
        self.my_task.start()

    # you can stop the task when the cog is unloaded
    async def cog_unload(self):
        self.my_task.stop()
        
    @tasks.loop(seconds=30)    
    async def my_task(self):
        
        # TODO: move donkey code to play_donkey command, run from donkey  
        """
        @commands.command()
        async def donkey(self, ctx: commands.Context):
            self.last_ctx = ctx
            await self.play_donkey(ctx)
            
        
        put this here
        if self.last_ctx is not None:
            await self.play_donkey(self.last_ctx)
        """
        
        
    @commands.command()
    async def donkey(self,ctx: commands.Context):
        # get the cog needed to join vc
        cog = self.bot.get_cog("COG_VC")
    
        if self.bot.isAllowed():
            self.bot.updateTimestamp()
            await cog.connect(ctx)
        else:
            return await ctx.send(f"I'm on a timeout, I've got {bot.timeTillAllowed()} seconds left to wait until I can annoy people again :(")
        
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


async def setup(bot):
    #bot.add_command(super_command)    
    await bot.add_cog(COG_Joiner(bot))



