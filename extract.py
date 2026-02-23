import requests
import json

def extract():
    url = "https://api.coingecko.com/api/v3/simple/price"

    params = {
        "x-cg-demo-api-key": "CG-dGUdQo7fFsuUJmBqhDH81v3E",
        "ids": "bitcoin,ethereum,solana",
        "vs_currencies": "usd",
        "include_market_cap": "true",
        "include_last_updated_at": "true"
    }

    response = requests.get(url, params)

    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"API request not successfully: {response.status_code}")