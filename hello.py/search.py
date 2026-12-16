import requests

from artwork import  get_artworks
from artists import get_artist





def main():
    artist= input("Artwork: ")
    artist = get_artist(query=artist, limit=3)
    for artist in artist:
        print(f"* {artist}")




def get_artworks(query, limit):
    try: 

      response = requests.get(
          "https://api.artic.edu/api/v1/artworks/search",
          params={"q": query, "limit": limit},

      )
      response.raise_for_status()
    except requests.HTTPError:
      return[]

    response = response.json()
    return [artwork["title"] for artwork in response["data"]]



main()