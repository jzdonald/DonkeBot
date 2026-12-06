# This example requires the 'message_content' intent.
#https://discordpy.readthedocs.io/en/stable/intro.html#prerequisites
import discord

intents = discord.Intents.default()
intents.message_content = True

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

client.run('MTU3OTIwODI0MTc2MDY5ODUzOA.GrF4gF.NBkBCmMi_A4UdkUm7q0zysWeaPTKw-J2OQgWkU')

