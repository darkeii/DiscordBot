import asyncio

import discord
from discord.ext import commands

class Moderation(commands.Cog):
    def __init__(self, client):
        self.client = client

    @commands.command()
    @commands.has_permissions(manage_messages=True)
    async def clr(self, ctx, count: int):
        await ctx.channel.purge(limit=count + 1)            # +1 because it counts the command itself in those cleared messages
        await ctx.send(f"{count} message(s) cleared !", delete_after=1)           # to save us from that delay... we will use "delete_after"
        # await asyncio.sleep(0.3)
        # await ctx.channel.purge(limit=1)                  # bcz bot latency is 300 ms ... it sends 2 times HTTP request to discord api... which roughly
                                                            # takes around 1 second of delay after deleting the bulk messages

    @commands.command()
    @commands.has_permissions(kick_members=True)
    async def kick(self, ctx, member: discord.Member,* ,modreason: str):

        embed_message = discord.Embed(color= ctx.author.color)
        embed_message.set_author(name=f" KICKED by {ctx.author.display_name}", icon_url= ctx.author.avatar)
        embed_message.add_field(name="Reason", value= modreason)
        embed_message.set_thumbnail(url= member.avatar)

        try:
            await member.send(embed= embed_message)
        except discord.Forbidden:
            print("kick msg to DM failed")

        try:
            await ctx.guild.kick(member, reason=modreason)
            await ctx.send(embed=embed_message)
        except discord.Forbidden:
            await ctx.send("I don't have permission to kick this user (check role hierarchy).")


async def setup(client):
    await client.add_cog(Moderation(client))
