import random
import discord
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
    async def embed(self, ctx):
        embed_message = discord.Embed(title="This is a title", description="This is Description", color= ctx.author.color)          # or color = ctx.author.color()

        embed_message.set_author(name= f"Requested by {ctx.author.display_name}", icon_url= ctx.author.avatar)
        embed_message.set_thumbnail(url= ctx.guild.icon)
        embed_message.set_image(url= self.client.user.display_avatar)
        embed_message.add_field(name="Field name", value="Field value", inline=False)
        embed_message.set_footer(text= "This is a folder", icon_url=ctx.author.avatar)

        await ctx.send(embed= embed_message)


    @commands.command(
        usage="<r>, <p>, <s>",
        help="play Rock, Paper, Scissor with Yharim")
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

    @commands.command(
        help=f"greetings from Yharim")
    async def greet(self, ctx):
        greet_list = ["Hello", "Nǐ hǎo", "Konnichiwa", "Namaste", "Ciao", "Olá"]
        await ctx.author.send(random.choice(greet_list))

    @commands.command(
        help="flips a coin (Heads, Tails)")
    async def toss(self, ctx):
        await ctx.send(random.choice(["Heads.", "Tails."]))

    @commands.command(
        usage="<name1, name2, name3, ...>",
        help="Splits comma-separated names and randomly selects one")
    async def spin(self, ctx, *, items:str):
        items = self.remove_space(items.lower())
        items = items.split(",")

        await ctx.send(f"{random.choice(items)}.")

async def setup(client):
    await client.add_cog(Fun(client))