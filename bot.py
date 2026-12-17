
import os
import discord
from discord import app_commands

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

class MagnumBot(discord.Client):
    def __init__(self):
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

bot = MagnumBot()

@bot.event
async def on_ready():
    print(f"Magnum Bot aktif: {bot.user}")

@bot.tree.command(name="ping", description="Botun bağlantı hızını gösterir.")
async def ping(interaction: discord.Interaction):
    ms = round(bot.latency * 1000)
    await interaction.response.send_message(
        f"🏓 Magnum Bot | Gecikme: {ms} ms"
    )

@bot.tree.command(name="yardim", description="Magnum Bot komutlarını gösterir.")
async def yardim(interaction: discord.Interaction):
    mesaj = """
**⚔️ MAGNUM BOT KOMUTLARI**

`/ping` - Bot gecikmesi
`/yardim` - Yardım menüsü

Yeni komutlar yakında eklenecek!
"""
    await interaction.response.send_message(mesaj)

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN ayarlanmamış!")

bot.run(TOKEN)
