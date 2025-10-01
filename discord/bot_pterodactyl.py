import discord
from discord.ext import commands

TOKEN = "MTQyMjY3MDI4Njc2NzEyODYxNg.GowLBH.xcqiYxI7U7g1lUPE7schKdfXNGLPk5JrSvxQlg"
CHANNEL_ID = 1417535602806620322  # channel untuk relay notifikasi

intents = discord.Intents.default()
intents.messages = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"[INFO] Bot online as {bot.user}")

# Optional: jika ingin relay webhook PC ke channel Pterodactyl
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    # contoh filter
    if "Fish detected" in message.content:
        channel = bot.get_channel(CHANNEL_ID)
        await channel.send(message.content)

bot.run(TOKEN)
