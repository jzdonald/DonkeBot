from discord.ext import commands
import discord
import asyncio
class COG_VC(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self._voice = None
    @commands.command()
    async def connect(self, ctx: commands.Context):
        if ctx.author.voice is None:
            return await ctx.send("You are not connected to the voice channel!")
        if self._voice:
            return await ctx.send("I am already connected to a voice channel")
        self._voice = await ctx.author.voice.channel.connect()
        await ctx.send("Connected!")
    @commands.command()
    async def disconnect(self, ctx: commands.Context):
        if ctx.voice_client is None:
            return await ctx.send("I am not connected to the voice channel!")
        await ctx.voice_client.disconnect()
        await ctx.send("Disconnected!")
        self._voice = None
    @commands.command()
    async def play(self,ctx: commands.Context, file: str = commands.parameter(default="Monkebot_cut.wav", description="file name")):
        if ctx.voice_client is None:
            return await ctx.send("I am not connected to the voice channel!")

        source = discord.PCMVolumeTransformer(
            discord.FFmpegPCMAudio(
                f"./media/{file}",
                executable="ffmpeg"
            ),
            volume=1.0)
        ctx.voice_client.play(source)
        await ctx.send(f"Playing `{file}` :musical_note:")
    
    @commands.command()
    async def donkey(self,ctx: commands.Context):
        if self.bot.isAllowed():
            await self.connect(ctx)
            # TODO: fix donkey not aborting when vc is empty and command called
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
        await self.disconnect(ctx)
        
        self.bot.updateTimestamp()

    
    
async def setup(bot):
    #bot.add_command(super_command)    
    await bot.add_cog(COG_VC(bot))



