
import os
import discord
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents,
    help_command=None
)

@bot.event
async def on_ready():
    print(f"Magnum Bot aktif: {bot.user}")
    print("Prefix sistemi: !")

@bot.command()
async def ping(ctx):
    ms = round(bot.latency * 1000)
    await ctx.send(f"🏓 Magnum Bot | Gecikme: {ms} ms")

@bot.command()
async def yardim(ctx):
    mesaj = """
**⚔️ MAGNUM BOT KOMUTLARI**

**Temel Komutlar**
`!ping` - Bot gecikmesi
`!yardim` - Yardım menüsü

Yeni komutlar yakında eklenecek!
"""
    await ctx.send(mesaj)

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN ayarlanmamış!")

bot.run(TOKEN)
