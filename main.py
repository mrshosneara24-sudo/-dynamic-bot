import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

  bot = commands.Bot(command_prefix='!', intents=intents, help_command=None)

@bot.event
async def on_ready():
    print(f"𝐃𝐘𝐍𝐀𝐌𝐈𝐂 Online - {bot.user}")
    await bot.change_presence(activity=discord.Game(name="𝐃𝐘𝐍𝐀𝐌𝐈𝐂 | !help"))

@bot.command()
async def ping(ctx):
    await ctx.send(f"Pong! 🏓 {round(bot.latency * 1000)}ms")

@bot.command()
async def help(ctx):
    embed = discord.Embed(title="𝐃𝐘𝐍𝐀𝐌𝐈𝐂 - Help", description="Prefix: `!`", color=0xFFD700)
    embed.add_field(name="!ping", value="Bot er ping dekhbe", inline=False)
    embed.add_field(name="!hello", value="Bot hello bolbe", inline=False)
    embed.add_field(name="!info", value="Server er info", inline=False)
    await ctx.send(embed=embed)

@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.mention}! Ami 𝐃𝐘𝐍𝐀𝐌𝐈𝐂 🔥")

@bot.command()
async def info(ctx):
    guild = ctx.guild
    await ctx.send(f"Server: {guild.name}\nMembers: {guild.member_count}")

@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name="general")
    if channel:
        await channel.send(f"Welcome {member.mention} to 𝐃𝐘𝐍𝐀𝐌𝐈𝐂! 🔥")

bot.run(os.getenv("TOKEN"))
