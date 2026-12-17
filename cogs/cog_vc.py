from discord.ext import commands
import discord
class COG_VC(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
            
    @commands.command()
    async def connect(ctx: commands.Context):
        if ctx.author.voice is None:
            return await ctx.send("You are not connected to the voice channel!")
        await ctx.author.voice.channel.connect()
        await ctx.send("Connected!")
    @commands.command()
    async def disconnect(ctx: commands.Context):
        if ctx.voice_client is None:
            return await ctx.send("I am not connected to the voice channel!")
        await ctx.voice_client.disconnect()
        await ctx.send("Disconnected!")
    @commands.command()
    async def play(ctx: commands.Context, file: str = commands.parameter(default="Monkebot_cut.wav", description="file name")):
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

def setup(bot):
    bot.add_cog(COG_VC(bot))

