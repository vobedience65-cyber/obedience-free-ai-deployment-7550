import requests
import asyncio

async def fetch_data():
    # Récupérer les données depuis une API
    url = 'https://example.com/api/data'
    response = await asyncio.to_thread(requests.get, url)
    # Traiter les données
    data = response.json()
    return data

async def main():
    data = await fetch_data()
    print(data)

asyncio.run(main())