import random
from discord.ext import commands

class Fun(commands.Cog):
    def __init__(self, client):
        self.client = client

    def remove_space(self, text):
        chars = []
        for char in text:
            if char != " ":
                chars.append(char)
        return "".join(chars)

    @commands.command()
    async def rps(self, ctx, * , item):         #rock, paper, scissor game
        user_choice = self.remove_space(item.lower())
        bot_choice = random.choice(["r", "p", "s"])

        rps = {
            "r": "Rock",
            "p": "Paper",
            "s": "Scissors",
        }

        if ((user_choice == "r" and bot_choice == "s") or
            (user_choice == "p" and bot_choice == "r") or
            (user_choice == "s" and bot_choice == "p")):
            await ctx.send(f"{rps[bot_choice]}.")
            await ctx.send(f"You WON.")
        elif ((user_choice == "r" and bot_choice == "p") or
              (user_choice == "p" and bot_choice == "s") or
              (user_choice == "s" and bot_choice == "r")):
            await ctx.send(f"{rps[bot_choice]}.")
            await ctx.send(f"You LOST.")
        elif (user_choice == bot_choice):
            await  ctx.send(f"DRAW.")
        else:
            await ctx.send(f"type r, p, s")

    @commands.command()
    async def greet(self, ctx):
        greet_list = ["Hello", "Nǐ hǎo", "Konnichiwa", "Namaste", "Ciao", "Olá"]
        await ctx.author.send(random.choice(greet_list))

    @commands.command()
    async def toss(self, ctx):
        await ctx.send(random.choice(["Heads.", "Tails."]))

    @commands.command(
        brief="Pick a random winner from a list",
        help="Splits comma-separated names and randomly selects one.",
        usage="<name1, name2, ...>"
    )
    @commands.command()
    async def spin(self, ctx, *, items):
        items = self.remove_space(items.lower())
        items = items.split(",")

        await ctx.send(f"{random.choice(items)}.")

async def setup(client):
    await client.add_cog(Fun(client))