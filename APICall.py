from requests import get, exceptions
from sys import exit

def call_API():

    try:
        #calling the api
        response = get("https://api.tvmaze.com/shows", timeout=10)
        
        response.raise_for_status()
        
        # error handling
    except requests.exceptions.Timeout:
        print("The request timed out!")
        sys.exit(1)

    except requests.exceptions.ConnectionError:
        print("Could not connect to TVmaze!")
        sys.exit(1)

    except requests.exceptions.HTTPError as e:
        print(f"HTTP error:", e)
        sys.exit(1)
    
    finally:
        return get_shows_and_genres(response.json())
    

def get_shows_and_genres(shows):
    shows_list = []
    genres = set()

    for show in shows:
        shows_list.append({"id": show["id"], "name": show["name"], "genres": show["genres"], "rating":show["rating"]["average"], "summary": show["summary"]})
        genres.update(show["genres"])

    result = [[],shows_list]

    for genre in genres:
        result[0].append(genre.lower())

    return result


if __name__ == "__main__":
    call_API()

