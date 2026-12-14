import discord
import logging
import os
import asyncio
from discord.ext import commands
from dotenv import load_dotenv


# setup dotenv so we can get our discord bot token from .env
load_dotenv()
token = os.getenv('DISCORD_TOKEN')


handler= logging.FileHandler(filename='./logs/discord.log', encoding='utf-8', mode='w')
myIntents = discord.Intents.default()
myIntents.message_content = True

bot = commands.Bot(command_prefix=".", intents=myIntents)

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
async def pause(ctx: commands.Context):
    if ctx.voice_client is None:
        return await ctx.send("I am not connected to the voice channel!")
    if ctx.voice_client.is_playing():
        ctx.voice_client.pause()
        await ctx.send("Paused!")


@bot.command()
async def resume(ctx: commands.Context):
    if ctx.voice_client is None:
        return await ctx.send("I am not connected to the voice channel!")
    if ctx.voice_client.is_paused():
        ctx.voice_client.resume()
        await ctx.send("Resumed playing!")

@bot.command()
async def play(ctx: commands.Context, file: str):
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
    # try to join voice channel (if there is any with users in it)
    if ctx.author.voice is None:
        return await ctx.send("You are not connected to the voice channel!")
    await ctx.author.voice.channel.connect()
    await ctx.send("Connected!")
    
    source = discord.PCMVolumeTransformer(
        discord.FFmpegPCMAudio(
            f"./media/Monkebot_cut.wav",
            executable="ffmpeg"
        ),
        volume=1.3)
        
    await ctx.send("playing monkey sound")
    ctx.voice_client.play(source)
    
    while ctx.voice_client.is_playing():
        await asyncio.sleep(1)
    await ctx.voice_client.disconnect()
    await ctx.send("Disconnected!")
@bot.command()
async def volume(ctx: commands.Context, volume: int):
    ctx.voice_client.source.volume = volume / 100
    await ctx.send(f"Changed volume to {volume}%")
    
@bot.command()
async def help(ctx:commands.Context):
    # TODO: display help page
    pass
bot.run(token)
