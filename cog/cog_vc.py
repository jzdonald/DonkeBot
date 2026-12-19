from discord.ext import commands
import discord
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
    
    # join a specific voice channel by its instance
    
    async def connect_specific(self, vc: discord.VoiceClient):
        pass
    # disconnect from specific voice channel by its instance
    @commands.command()
    async def disconnect_specific(self, vc: discord.VoiceClient):
        await self._voice.disconnect()
    # play a sound inside specific voice channel
    async def play_specific(self, vc: discord.VoiceCleint, file: str, volume: float):
        pass
    
    
async def setup(bot):
    #bot.add_command(super_command)    
    await bot.add_cog(COG_VC(bot))



