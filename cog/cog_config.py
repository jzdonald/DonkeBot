from discord.ext import commands
import discord
MAX_TIMEOUT=360
class COG_Config(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    @commands.command()
    async def setCooldown(self,ctx: commands.Context, cooldown_val:str): # TODO: change this to more fitting name e.g. setNextJoin
        # TODO: fix bot joining indefinetely if you set cooldown_Val to 1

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
        """Change when bot joins next"""
        # roll using bot logic
        
        # TODO move this to DonkeyBot
        result = self.bot.roll()
        self.bot.updateJoinInterval(result)
        
        return await ctx.send(f"Roll sucessfull, bot will join in {result} minutes ")
    @commands.command()
    async def changeFrequency(self, ctx: commands.Context,
                                    frequency: str = commands.parameter(default="VERY_HIGH", description="Choose between LOW, MID, HIGH, VERY_HIGH")):
        """Choose between: LOW, MID, HIGH, VERY_HIGH"""
        match frequency:
            case "LOW":
                self.bot.changeFrequency(self.bot.JoinFrequency.LOW)
            case "MID":
                self.bot.changeFrequency(self.bot.JoinFrequency.MID)
            case "HIGH":
                self.bot.changeFrequency(self.bot.JoinFrequency.HIGH)
            case "VERY_HIGH":
                self.bot.changeFrequency(self.bot.JoinFrequency.VERY_HIGH)
        await ctx.send(f"I will now only join with {frequency} frequency")
    @commands.command()
    async def when(self, ctx: commands.Context):
        # get cog_joiner and get datetime object for next task iteration 
        cog_joiner = self.bot.get_cog("COG_JOINER")
        next_join = cog_joiner.join_task.next_iteration
        
        return await ctx.send(f"I will join again at {next_join}")
    @commands.command()
    async def getJoinInterval(self, ctx: commands.Context):
        return await ctx.send(f"{self.bot.getJoinInterval()} minutes")
async def setup(bot):
    #bot.add_command(super_command)    
    await bot.add_cog(COG_Config(bot))


