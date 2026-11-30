import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("HENRIK_API_KEY")
BASE_URL = "https://api.henrikdev.xyz/valorant/"
HEADERS = {"Authorization": API_KEY}

# IGN = input("IGN : ")
IGN = "Darky#UwUwU"
IGN = IGN.split("#")


def get_mmr():
    url = f"{BASE_URL}v3/mmr/ap/pc/{IGN[0]}/{IGN[1]}"
    res = requests.get(url, headers=HEADERS)
    res.raise_for_status()
    full_dictionary = res.json()             # it is a dictionary storing the two keys "status" and "data" --where data is also a dictionary holding all the info inside it (2D dict.)
    data = full_dictionary["data"]           # makes a clean dictionary names data... and store

    for key, value in data.items():
        print(f"key : {key} == {value}")


get_mmr()


