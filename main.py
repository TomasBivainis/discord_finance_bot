import discord
from discord.ext import commands
from dotenv import load_dotenv
import os

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

# Intents let the bot read messages and see users
intents = discord.Intents.default()
intents.message_content = True

# Create bot with command prefix "!"
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
  print(f"Logged in as {bot.user}")

@bot.command()
async def ping(ctx):
  await ctx.send("Pong!")

# Run the bot
bot.run(DISCORD_TOKEN)
