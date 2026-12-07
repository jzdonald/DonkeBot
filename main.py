# This example requires the 'message_content' intent.
#https://discordpy.readthedocs.io/en/stable/intro.html#prerequisites
import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler= logging.FileHandler(filename='./logs/discord.log', encoding='utf-8', mode='w')


intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='*', intent=intents)

# register new bot that has permission to read message_content
client = discord.Client(intents=intents)



@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('$hello'):
        await message.channel.send('Hello!')



@bot.command()
async def joinDbg(ctx, arg):
    await ctx.send("I will join voice channel {vc_name} now!".format(vc_name=arg))

client.run('MTU3OTIwODI0MTc2MDY5ODUzOA.GrF4gF.NBkBCmMi_A4UdkUm7q0zysWeaPTKw-J2OQgWkU')

