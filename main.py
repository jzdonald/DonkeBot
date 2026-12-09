# This example requires the 'message_content' intent.
# https://discordpy.readthedocs.io/en/stable/intro.html#prerequisites
FFMPEG_PATH="/usr/bin/ffmpeg"
AUDIO_PATH="./media/Monkebot.wav"
GUILD_ID=""
import discord
from discord import app_commands
import logging
import os

from dotenv import load_dotenv
from discord.ext import commands

load_dotenv()
token = os.getenv('DISCORD_TOKEN')
GUILD_ID=os.getenv('GUILD_ID')

handler= logging.FileHandler(filename='./logs/discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    # do sth on bot shutdown/start
    return
@bot.event
async def setup_hook():
    # do stuff when bot is online
    print(f'We have logged in as {bot.user.name}')
    print(f"My Guild ID is {GUILD_ID}")
    
    
    # following is only for test purposes:
    # save guild the bot is on
    #my_guild = discord.Object(id=GUILD_ID)
    
    # sync slash commands so they come available on the server
    #await bot.tree.sync(guild=my_guild)

@bot.event
async def on_member_join(member):
    # send welcome message to new member
    await member.send("Welcome to the server uh-uh ah-ah")
@bot.event
async def on_message(message):
    #print(message.guild.id)
    if message.author == bot.user:
        # we don't want to reply to ourselves 
        # except our ape bot is by chance schizophrenic
        return
    
    if "banana" in message.content.lower():
        await message.channel.send(f"Have I heard banana, {message.author.mention}? uh-uh ah-ah") 
        
    # needs to be inside on_message() event
    # allows bot to continue processing rest of the command
    await bot.process_commands(message)
        
        

        
@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.mention} uh-uh ah-uh")
@bot.command()
async def ping(ctx: commands.Context) -> None:  
    await ctx.send(f"> Pong! {round(bot.latency * 1000)}ms")

@bot.tree.command(name="play", description="Join vc to test ape sound")
@app_commands.describe(target_vc="voice channel to join")
async def play(interaction: discord.Interaction, target_vc: str):
    # normally bot actions should be done with in 3 seconds
    # joining the vc and playing a sound might take longer
    # so we need to announce that discord w this command
    await interaction.response.defer()
    
    voice_channel = interaction.user.voice.channel
    
    if voice_channel is None:
        await interaction.followup.send("You must be in a voice channel to test this!")
        return
    
    voice_client = interaction.guild.voice_client    
    
    if voice_client is None:
        # bot is not in a voice channel yet, so let it join
        voice_client = await voice_channel.connect()
    elif voice_channel != voice_client.channel:
        # if bot is connected, make sure that the user that send the cmd is in the same channel
        await voice_client.move_to(voice_channel)
    
    
    source = discord.FFmpegOpusAudio(AUDIO_PATH,executable=FFMPEG_PATH, bitrate=96)
    # load audio source
    source = discord.FFmpegOpusAudio(AUDIO_PATH, **ffmpeg_options, executable=FFMPEG_PATH)
    
    voice_client.play(source)
    
    
@bot.command()
async def synccmd(ctx):
    print("Trying to sync bot tree commands - synccmd()")
    fmt = await ctx.bot.tree.sync(guild=ctx.guild)
    await ctx.send(f"Synced {len(fmt)} commands to the current server")
    
    return

    
    
bot.setup_hook = setup_hook
bot.run(token, log_handler=handler, log_level=logging.DEBUG)



