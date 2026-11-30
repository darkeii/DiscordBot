import os
import json
import requests
import unicodedata
from dotenv import load_dotenv

def pad_name(text, width):
    visual_len = sum(2 if unicodedata.east_asian_width(c) in ('W', 'F') else 1 for c in text)
    return text + " " * max(0, width - visual_len)

def get_mmr(BASE_URL, IGN, HEADERS):
    url = f"{BASE_URL}v3/mmr/ap/pc/{IGN[0]}/{IGN[1]}"
    res = requests.get(url, headers=HEADERS)
    res.raise_for_status()                   # checks the HTTP status code : 200-299 = None
    full_dictionary = res.json()             # it is a dictionary storing the two keys "status" and "data" --where data is also a dictionary holding all the info inside it (2D dict.)
    data = full_dictionary["data"]           # makes a clean dictionary names data... and store

    print(f"IGN: {IGN[0]}#{IGN[1]}")
    print(f"Peak: {data["peak"].get("tier").get("name")}")
    print(f"current: {data["current"].get("tier").get("name")} ( {data["current"].get("rr")}rr )\n")

    number_of_seasons = len(data["seasonal"])
    season = data["seasonal"]

    for i in range(number_of_seasons -1, number_of_seasons -1 -5, -1):
        if i == number_of_seasons -1:
            suffix = "--current"
        else:
            suffix = ""

        print(f"season: {season[i].get("season").get("short")} [{season[i].get("act_rank").get("name")}] |matches: {season[i].get("games")} || wins: {season[i].get("wins")}|  {suffix}")

def get_last_match(BASE_URL, IGN, HEADERS):
    url = f"{BASE_URL}v4/matches/ap/pc/{IGN[0]}/{IGN[1]}"
    res = requests.get(url, headers=HEADERS)
    res.raise_for_status()
    full_dictionary = res.json()
    data = full_dictionary["data"]

def get_match_by_id(BASE_URL, HEADERS):
    match_id = "58f0b21b-f8d1-40d5-8b8a-ba1a50c2ba9f"
    url = f"{BASE_URL}v4/match/ap/{match_id}"
    res = requests.get(url, headers=HEADERS)
    res.raise_for_status()
    full_dictionary = res.json()
    data = full_dictionary["data"]


    print(f"Map: {data["metadata"]['map']['name']} ({data["metadata"]['queue']['name']})")
    print(f"Match ID: {data["metadata"].get("match_id")}")
    print(f"MVP: {data["metadata"]['mvp']['name']}#{data["metadata"]['mvp']['tag']}")

    print(f"------------------------------------PLAYERS-----------------------------------------------\n")
    RED = "\033[91m"
    BLUE = "\033[94m"
    RESET = "\033[0m"
    count = 0
    total_rounds = len(data["rounds"])
    print(f"------NAME---------------AGENT---------ACS------------(K/ D/ A)--------PERFORMANCE SCORE")
    for player in data["players"]:
        count += 1
        if player.get("team_id") == "Blue":
            color = BLUE
        elif player.get("team_id") == "Red":
            color = RED

        name = pad_name(player.get("name"), 20)
        agent = f"[{player['agent'].get('name')}]"
        acs = round(player["stats"]["score"] / total_rounds)
        kda = f"({player['stats']['kills']}/ {player['stats']['deaths']}/ {player['stats']['assists']})"
        perf = round(player["performance"]["score"])

        print(f"{count:>2}) {color}{name}{RESET} {agent:<12} {acs:>4}           {kda:<20} {perf:>5}")


def main():
    load_dotenv()

    API_KEY = os.getenv("HENRIK_API_KEY")
    BASE_URL = "https://api.henrikdev.xyz/valorant/"
    HEADERS = {"Authorization": API_KEY}

    # IGN = input("IGN : ")
    IGN = "Darky#UwUwU"
    IGN = IGN.split("#")

    # get_mmr(BASE_URL, API_KEY, IGN, HEADERS)
    get_match_by_id(BASE_URL, HEADERS)


if __name__ == "__main__":
    main()