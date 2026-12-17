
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
  
@bot.event
async def on_member_join(member):
    kanal = discord.utils.get(
        member.guild.text_channels,
        name="genel"
    )

    if kanal is None:
        return

    embed = discord.Embed(
        title="🎉 MAGNUM BOT | HOŞ GELDİN!",
        description=f"{member.mention}, sunucumuza hoş geldin!",
        color=discord.Color.gold()
    )

    embed.set_thumbnail(url=member.display_avatar.url)
    embed.set_footer(text=f"Üye numarası: {member.guild.member_count}")

    await kanal.send(embed=embed)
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

@bot.command()
async def ticket(ctx):
    guild = ctx.guild

    if guild is None:
        return

    kategori = discord.utils.get(
        guild.categories,
        name="🎫 DESTEK"
    )

    if kategori is None:
        kategori = await guild.create_category("🎫 DESTEK")

    kanal_adi = f"destek-{ctx.author.name.lower()}"

    mevcut = discord.utils.get(
        kategori.text_channels,
        name=kanal_adi
    )

    if mevcut:
        await ctx.send("❌ Zaten açık bir destek kanalın var!")
        return

    izinler = {
        guild.default_role: discord.PermissionOverwrite(
            view_channel=False
        ),
        ctx.author: discord.PermissionOverwrite(
            view_channel=True,
            send_messages=True,
            read_message_history=True
        ),
        guild.me: discord.PermissionOverwrite(
            view_channel=True,
            send_messages=True,
            read_message_history=True
        )
    }

    kanal = await guild.create_text_channel(
        kanal_adi,
        category=kategori,
        overwrites=izinler
    )

    await kanal.send(
        f"🎫 Hoş geldin {ctx.author.mention}!\n"
        "Destek talebini buraya yazabilirsin.\n"
        "`!kapat` ile ticket kapatılır."
    )

    await ctx.send(f"✅ Ticket oluşturuldu: {kanal.mention}")

@bot.command()
async def kapat(ctx):
    if not ctx.channel.name.startswith("destek-"):
        await ctx.send("❌ Bu komut sadece ticket kanalında kullanılabilir.")
        return

    sahip = any(
        overwrite.view_channel is True
        for target, overwrite in ctx.channel.overwrites.items()
        if target == ctx.author
    )

    yetkili = ctx.author.guild_permissions.manage_channels

    if not sahip and not yetkili:
        await ctx.send("❌ Bu ticketı kapatma yetkin yok!")
        return

    await ctx.send("🔒 Ticket 5 saniye içinde kapatılacak.")

    import asyncio
    await asyncio.sleep(5)
    await ctx.channel.delete()

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN ayarlanmamış!")

bot.run(TOKEN)
