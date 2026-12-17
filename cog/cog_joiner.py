from discord.ext import commands
import discord
class COG_Joiner(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    # you can start the task when the cog is loaded        
    async def cog_load(self):
        self.my_task.start()

    # you can stop the task when the cog is unloaded
    async def cog_unload(self):
        self.my_task.stop()
        
    @tasks.loop(seconds=10)    
    async def my_task(self):
                
        print("Hello!")

async def setup(bot):
    #bot.add_command(super_command)    
    await bot.add_cog(COG_Joiner(bot))



