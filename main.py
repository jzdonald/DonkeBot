import discord
from discord.ext import commands




class MyClient(discord.Client):
    async def on_ready(self):
        print(f'Logged on as {self.user}!')

    async def on_message(self, message):
        print(f'Message from {message.author}: {message.content}')

intents = discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)
client.run('my token goes here')

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.command()
async def echo(user, arg):
    await user.send(arg)
