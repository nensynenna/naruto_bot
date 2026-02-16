import os
import time
from twitchio.ext import commands
from dotenv import load_dotenv

load_dotenv()
# print("TWITCH_TOKEN exists:", "TWITCH_TOKEN" in os.environ)
# print("TWITCH_NICK:", os.getenv("TWITCH_NICK"))
# print("TWITCH_CHANNEL:", os.getenv("TWITCH_CHANNEL"))


RESPONSE = "Коли буде Наруто, буде анонс в телеграмі каналі"
TRIGGERS = ["коли наруто", "наруто буде", "наруто"]

COOLDOWN_SECONDS = int(os.getenv("COOLDOWN_SECONDS", "15"))

class Bot(commands.Bot):
    def __init__(self):
        token = os.environ["TWITCH_TOKEN"]
        nick = os.environ["TWITCH_NICK"]
        channel = os.environ["TWITCH_CHANNEL"]

        super().__init__(
            token=token,
            nick=nick,
            prefix="!",
            initial_channels=[channel],
        )
        self._last_reply_ts = 0.0

    async def event_ready(self):
        print(f"✅ Logged in as {self.nick}")

    async def event_message(self, message):
        if message.echo:
            return

        text = (message.content or "").lower()

        if any(t in text for t in TRIGGERS):
            now = time.time()
            if now - self._last_reply_ts >= COOLDOWN_SECONDS:
                await message.channel.send(RESPONSE)
                self._last_reply_ts = now
            return

        await self.handle_commands(message)

def run():
    Bot().run()

if __name__ == "__main__":
    run()
