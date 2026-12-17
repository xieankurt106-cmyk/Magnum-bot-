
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

@bot.command()
@commands.has_permissions(manage_messages=True)
async def duyuru(ctx, *, mesaj):
    embed = discord.Embed(
        title="📢 MAGNUM BOT | DUYURU",
        description=mesaj,
        color=discord.Color.gold()
    )

    embed.set_footer(
        text=f"Duyuran: {ctx.author}"
    )

    await ctx.send(embed=embed)
    await ctx.message.delete()
@duyuru.error
async def duyuru_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ Bu komutu kullanmak için Mesajları Yönet yetkisi gerekiyor.")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("❌ Kullanım: !duyuru <mesaj>") 
@bot.command()
async def anket(ctx, *, soru):
    embed = discord.Embed(
        title="📊 MAGNUM BOT | ANKET",
        description=f"**{soru}**\n\n👍 Evet\n\n👎 Hayır",
        color=discord.Color.gold()
    )

    embed.set_footer(text=f"Anketi oluşturan: {ctx.author}")

    mesaj = await ctx.send(embed=embed)

    await mesaj.add_reaction("👍")
    await mesaj.add_reaction("👎")

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN ayarlanmamış!")

bot.run(TOKEN)
