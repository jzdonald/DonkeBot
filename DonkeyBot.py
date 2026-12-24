# based on https://fallendeity.github.io/discord.py-masterclass/creating-a-bot/#using-commands-and-events
import datetime
import logging
import os
import traceback
import typing
import time
import aiohttp
import discord
from discord.ext import commands
from dotenv import load_dotenv
from BotLogic import BotLogic

class DonkeyBot(commands.Bot, BotLogic):
    client: aiohttp.ClientSession
    _uptime: datetime.datetime = datetime.datetime.utcnow()
    
    def __init__(self, prefix: str, ext_dir: str, *args: typing.Any, **kwargs: typing.Any) -> None:
        intents = discord.Intents.default()
        intents.members = True
        intents.message_content = True
        
        #super().__init__(*args, **kwargs, command_prefix=commands.when_mentioned_or(prefix), intents=intents)
        commands.Bot.__init__(self,*args, **kwargs, command_prefix=commands.when_mentioned_or(prefix), intents=intents)
        BotLogic.__init__(self)
        self.logger = logging.getLogger(self.__class__.__name__)
        self.ext_dir = ext_dir
        self.synced = False

    def getTz(self):
        return time.tzname[1] if time.localtime().tm_isdst else time.tzname[0]        
    async def _load_extensions(self) -> None:
        if not os.path.isdir(self.ext_dir):
            self.logger.error(f"Extension directory {self.ext_dir} does not exist.")
            return
        for filename in os.listdir(self.ext_dir):
            if filename.endswith(".py") and not filename.startswith("_"):
                try:
                    await self.load_extension(f"{self.ext_dir}.{filename[:-3]}")
                    self.logger.info(f"Loaded extension {filename[:-3]}")
                except commands.ExtensionError:
                    self.logger.error(f"Failed to load extension {filename[:-3]}\n{traceback.format_exc()}")

    async def on_error(self, event_method: str, *args: typing.Any, **kwargs: typing.Any) -> None:
        self.logger.error(f"An error occurred in {event_method}.\n{traceback.format_exc()}")

    async def on_ready(self) -> None:
        self.logger.info(f"Logged in as {self.user} ({self.user.id})")
        
        # start bot join task so that it will join automatically
        self._start_auto_mode()

    async def setup_hook(self) -> None:
        self.client = aiohttp.ClientSession()
        await self._load_extensions()
        if not self.synced:
            await self.tree.sync()
            self.synced = not self.synced
            self.logger.info("Synced command tree")
        
    def _start_auto_mode(self):
        # Bot is set to auto mode meaning that it will monitor the server
        # and join the most active voice channel in random intervals
        cog_joiner = self.get_cog("COG_Joiner")
        
        join_interval = self.getJoinInterval()
        
        cog_joiner.changeTaskInterval(join_interval)
        
        cog_joiner.join_task.start()
        
        self.logger.info(f"AUTO MODE ON: Bot will now join most active voice channel in random intervals")
        self.logger.info(f"\tInterval set to {join_interval}") 
        
        
    async def close(self) -> None:
        await super().close()
        await self.client.close()

    def run(self, *args: typing.Any, **kwargs: typing.Any) -> None:
        load_dotenv()
        try:
            super().run(str(os.getenv("DISCORD_TOKEN")), *args, **kwargs)
        except (discord.LoginFailure, KeyboardInterrupt):
            self.logger.info("Exiting...")
            exit()

    @property
    def user(self) -> discord.ClientUser:
        assert super().user, "Bot is not ready yet"
        return typing.cast(discord.ClientUser, super().user)

    @property
    def uptime(self) -> datetime.timedelta:
        return datetime.datetime.utcnow() - self._uptime
    
def main() -> None:
    logging.basicConfig(level=logging.INFO, format="[%(asctime)s] %(levelname)s: %(message)s")
    bot = DonkeyBot(prefix=".", ext_dir="cog")
    bot.run()


if __name__ == "__main__":
    main()
