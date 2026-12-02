import os
from discord.ext import commands

from riot_api import get_mmr, get_last_match, get_match_by_id

class Valorant(commands.Cog):       #Cog is a class inside commands module (imported above)
    def __init__(self, client):
        self.client = client


    @commands.command(
        usage="<match_id>",
        help="fetches your scorecard of that match"
    )
    async def matchid(self, ctx, *, match_id):
        API_KEY = os.getenv("HENRIK_API_KEY")
        BASE_URL = "https://api.henrikdev.xyz/valorant/"
        HEADERS = {"Authorization": API_KEY}

        result = get_match_by_id(BASE_URL, HEADERS, match_id)
        await ctx.send(f"```ansi\n{result}\n```")


async def setup(client):
    await client.add_cog(Valorant(client))