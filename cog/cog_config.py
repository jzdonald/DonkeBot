from discord.ext import commands
import discord
MAX_TIMEOUT=360
class COG_Config(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    @commands.command()
    async def setCooldown(self,ctx: commands.Context, cooldown_val:str):
        try:
            value = int(cooldown_val)
        except ValueError:
            return await ctx.send(f"Invalid input!")
        if (value > 0) and (value <= self.bot.MAX_TIMEOUT):
            self.bot.updateJoinInterval(value)
            return await ctx.send(f"Bot cooldown interval set to {value}")
        else:
            return await ctx.send(f"{value} is not a valid value for the bot cooldown. Value must be greater than 0 and smaller or equal to 360 Minutes")
    @commands.command()
    async def reroll(self, ctx: commands.Context):
        # roll using bot logic
        result = self.bot.roll()
        self.bot.updateJoinInterval(result)
        
        return await ctx.send(f"Roll sucessfull, bot will join in {self.bot.roll()} minutes ")

async def setup(bot):
    #bot.add_command(super_command)    
    await bot.add_cog(COG_Config(bot))


