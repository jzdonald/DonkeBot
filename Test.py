import discord
import logging
from discord.ext import commands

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
"""
@bot.command()
async def play(ctx: commands.Context, file: str):
    if ctx.voice_client is None:
        return await ctx.send("I am not connected to the voice channel!")
    #ctx.voice_client.play(discord.PCMVolumeTransformer(discord.FFmpegPCMAudio(f"./media/{file}")))
    #ctx.voice_client.play(discord.FFmpegOpusAudio(f"./media/{file}",executable="/usr/bin/ffmpeg"))
    source = discord.PCMVolumeTransformer(
        discord.FFmpegPCMAudio(
            f"./media/{file}",
#            executable="/usr/bin/ffmpeg"
        ),
        volume=1.0)
    ctx.voice_client.play(source)
    await ctx.send(f"Playing `{file}` :musical_note:")
"""
@bot.command()
async def play(ctx: commands.Context, file: str):
    if ctx.voice_client is None:
        return await ctx.send("I am not connected to the voice channel!")
    #ctx.voice_client.play(discord.PCMVolumeTransformer(discord.FFmpegPCMAudio(>
    #ctx.voice_client.play(discord.FFmpegOpusAudio(f"./media/{file}",executable>
    source = discord.PCMVolumeTransformer(
        discord.FFmpegPCMAudio(
            f"./media/{file}",
            executable="./ffmpeg-4.2.11/ffmpeg"
        ),
        volume=1.0)
    ctx.voice_client.play(source)
    await ctx.send(f"Playing `{file}` :musical_note:")

@bot.command()
async def volume(ctx: commands.Context, volume: int):
    ctx.voice_client.source.volume = volume / 100
    await ctx.send(f"Changed volume to {volume}%")
@bot.command()
async def sine(ctx: commands.Context, duration: int):
    ctx.voice_client.play(discord.PCMVolumeTransformer(
        discord.FFmpegPCMAudio(
            f"sine=frequency=440:duration={duration}",
            executable="/usr/bin/ffmpeg", pipe=True
        ),
        volume=1.0))
    await ctx.send(f"Playing `{file}` :musical_note:")
bot.run("MTU3OTIwODI0MTc2MDY5ODUzOA.GrF4gF.NBkBCmMi_A4UdkUm7q0zysWeaPTKw-J2OQgWkU")
