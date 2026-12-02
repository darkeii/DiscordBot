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
    @commands.bot_has_permissions(kick_members=True)
    async def kick(self, ctx, member: discord.Member, *, modreason="No reason provided"):
        if member == ctx.author:
            return await ctx.send("You cannot kick yourself.")
        if member == ctx.guild.owner or ctx.guild.me.top_role <= member.top_role:
            return await ctx.send("I don't have permission to kick this user (check role hierarchy).")
        if ctx.author != ctx.guild.owner and ctx.author.top_role <= member.top_role:
            return await ctx.send("You cannot kick someone with an equal or higher role than yours.")

        embed_message = discord.Embed(color=ctx.author.color)
        embed_message.set_author(name=f"{member.display_name} KICKED by {ctx.author.display_name}",
                                 icon_url=ctx.author.display_avatar)
        embed_message.add_field(name="Reason", value=modreason)
        embed_message.set_thumbnail(url=member.display_avatar)

        try:
            await member.send(embed=embed_message)
        except discord.Forbidden:
            pass

        await ctx.guild.kick(member, reason=modreason)
        await ctx.send(embed=embed_message)

    @commands.command()
    @commands.has_permissions(ban_members=True)
    @commands.bot_has_permissions(ban_members=True)
    async def ban(self, ctx, member: discord.Member, *, modreason="No reason provided"):
        if member == ctx.author:
            return await ctx.send("You cannot ban yourself.")
        if member == ctx.guild.owner or ctx.guild.me.top_role <= member.top_role:
            return await ctx.send("I don't have permission to ban this user (check role hierarchy).")
        if ctx.author != ctx.guild.owner and ctx.author.top_role <= member.top_role:
            return await ctx.send("You cannot ban someone with an equal or higher role than yours.")

        embed_message = discord.Embed(color=ctx.author.color)
        embed_message.set_author(name=f"{member.display_name} BANNED by {ctx.author.display_name}",
                                 icon_url=ctx.author.display_avatar)
        embed_message.add_field(name="Reason", value=modreason)
        embed_message.set_thumbnail(url=member.display_avatar)

        try:
            await member.send(embed=embed_message)
        except discord.Forbidden:
            pass

        await ctx.guild.ban(member, reason=modreason)
        await ctx.send(embed=embed_message)


    @commands.command(name="unban")
    @commands.guild_only()
    @commands.has_permissions(ban_members=True)
    async def unban(self, ctx, username: str):
        async for ban_entry in ctx.guild.bans():
            if ban_entry.user.name.lower() == username.lower():
                await ctx.guild.unban(ban_entry.user)
                await ctx.send(f"Unbanned **{ban_entry.user.name}**.")
                return
        await ctx.send("User not found in the ban list.")

    @commands.command()
    @commands.guild_only()
    @commands.has_permissions(ban_members=True)
    @commands.bot_has_permissions(ban_members=True)
    async def ban_list(self, ctx):
        banned_users = [ban_entry.user.name async for ban_entry in ctx.guild.bans()]

        if not banned_users:
            return await ctx.send("No users are currently banned.")

        await ctx.send(", ".join(banned_users))

async def setup(client):
    await client.add_cog(Moderation(client))
