from discord import app_commands
from CustomBot import CustomBot
from discord.ext import commands
import logging
class DonkeyBot(CustomBot):
    @bot.command()
    async def ping(ctx: commands.Context) -> None:  
        await ctx.send(f"> Pong! {round(bot.latency * 1000)}ms")
        
    @bot.command()
    async def connect(ctx: commands.Context):
        if ctx.author.voice is None:
            return await ctx.send("You are not connected to the voice channel!")
        await ctx.author.voice.channel.connect()
        await ctx.send("Connected!")
    @bot.command()
    async def disconnect(ctx: commands.Context):
        if ctx.voice_client is None:
            return await ctx.send("I am not connected to the voice channel!")
        await ctx.voice_client.disconnect()
        await ctx.send("Disconnected!")
    @bot.command()
    async def play(ctx: commands.Context):
    
        ctx.voice_client.play(discord.FFmpegPCMAudio("media/Monkebot.wav"))
def main() -> None:
    logging.basicConfig(level=logging.INFO, format="[%(asctime)s] %(levelname)s: %(message)s")
    bot = DonkeyBot(prefix="donkey!", ext_dir="cogs")
    bot.run()

    

if __name__ == "__main__":
    main()

