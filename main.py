# This example requires the 'message_content' intent.
# https://discordpy.readthedocs.io/en/stable/intro.html#prerequisites

import discord
import logging
import os

from dotenv import load_dotenv
from discord.ext import commands

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler= logging.FileHandler(filename='./logs/discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    # do stuff when bot is online
    print(f'We have logged in as {bot.user.name}')
@bot.event
async def on_member_join(member):
    # send welcome message to new member
    await member.send("Welcome to the server uh-uh ah-ah")
@bot.event
async def on_message(message):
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
    
bot.run(token, log_handler=handler, log_level=logging.DEBUG)



