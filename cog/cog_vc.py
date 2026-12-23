from discord.ext import commands
import discord
import asyncio
class Debug(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self._voice = None
    @commands.command()
    async def connect(self, ctx: commands.Context):
        """let bot join your vc"""
        if ctx.author.voice is None:
            return await ctx.send("You are not connected to the voice channel!")
        if self._voice:
            return await ctx.send("I am already connected to a voice channel")
        self._voice = await ctx.author.voice.channel.connect()
        await ctx.send("Connected!")
    @commands.command()
    async def disconnect(self, ctx: commands.Context):
        """let bot disconnect from vc you're in"""
        if ctx.voice_client is None:
            return await ctx.send("I am not connected to the voice channel!")
        await ctx.voice_client.disconnect()
        await ctx.send("Disconnected!")
        self._voice = None
    @commands.command()
    async def donkey(self,ctx: commands.Context):
        """let bot join the channel you in"""
        await self.connect(ctx)        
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
        await self.disconnect(ctx)

    
    
async def setup(bot):
    #bot.add_command(super_command)    
    await bot.add_cog(Debug(bot))



