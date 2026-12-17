import discord
import logging
import os
import asyncio

from discord.ext import commands, tasks
from dotenv import load_dotenv

from DonkeyBot import DonkeyBot
MAX_TIMEOUT=360
# setup dotenv so we can get our discord bot token from .env
load_dotenv()
token = os.getenv('DISCORD_TOKEN')


handler= logging.FileHandler(filename='./logs/discord.log', encoding='utf-8', mode='w')
myIntents = discord.Intents.default()
myIntents.message_content = True

bot = DonkeyBot(join_timeout=30)
STD_COOLDOWN = bot.getCooldown()

discord.utils.setup_logging(level=logging.DEBUG)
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
async def play(ctx: commands.Context, file: str = commands.parameter(default="NONE", description="file name")):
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
@bot.command()
async def donkey(ctx: commands.Context):
    if bot.isAllowed():
        bot.updateTimestamp()
        await connect(ctx)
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
    await disconnect(ctx)
@bot.command()
async def volume(ctx: commands.Context, volume: int):
    ctx.voice_client.source.volume = volume / 100
    await ctx.send(f"Changed volume to {volume}%")
@bot.command()
async def setCooldown(ctx: commands.Context, cooldown_val:str):
    try:
        value = int(cooldown_val)
    except ValueError:
        return await ctx.send(f"Invalid input!")
    if (value > 0) and (value <= MAX_TIMEOUT):
        bot.changeCooldownInterval(value)
        return await ctx.send(f"Bot cooldown interval set to {value}")
    else:
        return await ctx.send(f"{value} is not a valid value for the bot cooldown. Value must be greater than 0 and smaller or equal to 360 Minutes")
@bot.command()
async def reroll(ctx: commands.Context):
    # choose random number between
    return await ctx.send(f"Roll sucessfull, bot will join in {bot.roll()} minutes ")

bot.run(token)
