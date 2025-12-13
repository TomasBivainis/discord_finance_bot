import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
import stock_utils
import Errors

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
async def track(ctx, symbol: str):
  try:
    stock_utils.track_stock(symbol)
    await ctx.send(f'{symbol} is now being tracked!')
  except Exception as e:
    await ctx.send(e)
    
@bot.command()
async def untrack(ctx, symbol: str):
  try:
    stock_utils.untrack_stock(symbol)
    await ctx.send(f'{symbol} is no longer being tracked.')
  except Exception as e:
    await ctx.send(e)
  
@bot.command()
async def prices(ctx):
  stock_prices = stock_utils.get_tracked_stocks_prices()
  
  message = ""
  
  for stock, price in stock_prices.items():
    message += f'${stock} is now trading at {price}\n'
    
  await ctx.send(message)

# Run the bot
bot.run(DISCORD_TOKEN)
