import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents, help_command=None)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user}')
    print('Bot is Online!')

@bot.command()
async def ping(ctx):
    await ctx.send('Pong! Bot is Online! 🏓')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hello {ctx.author.mention}! 👋')

@bot.command()
async def help(ctx):
    embed = discord.Embed(title="Bot Commands", color=discord.Color.blue())
    embed.add_field(name="!ping", value="Check if bot is online", inline=False)
    embed.add_field(name="!hello", value="Say hello", inline=False)
    embed.add_field(name="!help", value="Show this list", inline=False)
    await ctx.send(embed=embed)

bot.run(os.getenv('TOKEN'))
