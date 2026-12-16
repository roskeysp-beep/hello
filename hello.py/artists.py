import requests

def get_artworks(query, limit):
    try: 

      response = requests.get(
          "https://api.artic.edu/api/v1/agent/search",
          params={"q": query, "limit": limit},

      )
      response.raise_for_status()
    except requests.HTTPError:
      return[]

    response = response.json()
    return [artist["title"] for artist in response["data"]]


    main()