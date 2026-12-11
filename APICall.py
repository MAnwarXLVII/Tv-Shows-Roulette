from requests import get, exceptions
from sys import exit

def call_API():

    try:
        #calling the api
        response = get("https://api.tvmaze.com/shows", timeout=10)
        
        response.raise_for_status()
        
        # error handling
    except exceptions.Timeout:
        print("The request timed out!")
        exit(1)

    except exceptions.ConnectionError:
        print("Could not connect to TVmaze!")
        exit(1)

    except exceptions.HTTPError as e:
        print(f"HTTP error:", e)
        exit(1)
    

    return get_shows_and_genres(response.json())
    

def get_shows_and_genres(shows):
    shows_list = []
    genres = set()

    for show in shows:
        shows_list.append({"id": show["id"], "name": show["name"], "genres": show["genres"], "rating":show["rating"]["average"], "summary": show["summary"]})
        genres.update(show["genres"])

    result = [[],shows_list]

    return return [genre.lower() for genre in genres], shows_list


if __name__ == "__main__":
    call_API()

