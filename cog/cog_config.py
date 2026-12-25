from discord.ext import commands
import discord
MAX_TIMEOUT=360
class Config(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    @commands.command()
    async def setCooldown(self,ctx: commands.Context, cooldown_val:str): # TODO: change this to more fitting name e.g. setNextJoin
        """ Set minutes till next bot join 1-360"""
        try:
            value = int(cooldown_val)
        except ValueError:
            return await ctx.send(f"Invalid input!")
        if (value > 0) and (value <= self.bot.MAX_TIMEOUT):
            # get cog_joiner and change next iteration
            cog_joiner = self.bot.get_cog("COG_Joiner")
            
            cog_joiner.setJoinInterval(value)
            # TODO add log msg to setCooldown
            return await ctx.send(f"Bot cooldown interval set to {value}")
        else:
            return await ctx.send(f"{value} is not a valid value for the bot cooldown. Value must be greater than 0 and smaller or equal to 360 Minutes")
    @commands.command()
    async def reroll(self, ctx: commands.Context):
        """randomize when bot joins next"""
        # TODO move this to DonkeyBot
        result = self.bot.roll()
        cog_joiner = self.bot.get_cog("COG_Joiner")
        cog_joiner.setJoinInterval(result)
        
        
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
            case _:
                return await ctx.send("Wrong frequency, please select LOW, MID, HIGH or VERY_HIGH")
        await ctx.send(f"I will now only join with {frequency} frequency")
    @commands.command()
    async def when(self, ctx: commands.Context):
        """Get time when bot joins next"""
        # get cog_joiner and get datetime object for next task iteration 
        cog_joiner = self.bot.get_cog("COG_Joiner")
        next_join = cog_joiner.getNextJoin()
        
        no_active_msg = "\nThough there are currently no active voice channels :(" if not cog_joiner.canJoin() else ""
        
        
        return await ctx.send(f"I will join again at {next_join} {no_active_msg}")
    
    @commands.command()
    async def mute(self, ctx: commands.Context):
        """ Mute bot till you type this command again """
        cog_joiner = self.bot.get_cog("COG_Joiner")
        status= cog_joiner.toggleMute()
        return await ctx.send(status)
async def setup(bot):
    #bot.add_command(super_command)    
    await bot.add_cog(Config(bot))


