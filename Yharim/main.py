import os
import discord
import random
import asyncio
from itertools import cycle
from discord.ext import commands, tasks
from dotenv import load_dotenv

# from riot_api import get_match_by_id, get_last_match, get_mmr

load_dotenv()
TOKEN= os.getenv("DISCORD_TOKEN")

client = commands.Bot(command_prefix="!", intents=discord.Intents.all())        #Creates the bot Object

bot_status = cycle(["!help"])

@tasks.loop(seconds=5)          #decorator from discord.ext.tasks : makes this function keep running in loop (every 5 seconds)
async def change_status():
    await client.change_presence(activity=discord.Game(next(bot_status)))

@client.event
async def on_ready():
    print("success: Bot is connected to Discord")
    change_status.start()                       # to start the @task.loop() functions we use .start() ... there are more functions like : [.stop(), .restart(), .is_running()]

async def load():
    for filename in os.listdir("./cogs"):       # os.listdir("./cogs") : returns a list of all files and folders inside ./cogs
        if filename.endswith(".py"):
            await client.load_extension(f"cogs.{filename[:-3]}")        # Slicing last 3 letter of the file : valorant.py to "valorant" in os.listdir("./cogs")
            print(f"{filename[:-3]} is loaded.")

async def main():
    async with client:
        await load()
        await  client.start(TOKEN)

# @client.command()
# async def ping(ctx):
#     bot_latency = round(client.latency * 1000)          # because client.latency is in seconds,
#     await ctx.send(f"{bot_latency} ms.")

@client.command()
async def greet(ctx):
    await ctx.author.send("Hello")

@client.command()
async def toss(ctx):
    await ctx.send(random.choice(["Heads", "Tails"]))

@client.command()
async def spin(ctx, *, items):
    item_list = items.split(",")
    await ctx.send(random.choice(item_list))

# @client.command()
# async def matchid(ctx, *, match_id):
#     API_KEY = os.getenv("HENRIK_API_KEY")
#     BASE_URL = "https://api.henrikdev.xyz/valorant/"
#     HEADERS = {"Authorization": API_KEY}
#
#     result = get_match_by_id(BASE_URL, HEADERS, match_id)
#     await ctx.send(f"```ansi\n{result}\n```")



# client.run(TOKEN)


# #BASIC INFRA
# intents = discord.Intents.default()
# intents.message_content = True
# client = Client(intents=intents)
# client.run(TOKEN)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot stopped.")