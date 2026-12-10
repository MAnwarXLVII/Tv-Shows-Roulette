from APICall import call_API
from random import choice, shuffle

from bs4 import BeautifulSoup


def main():
    genres, shows = call_API()

    # getting the user preferred genre
    
    selected_genre = input("Please select a genre: ")
    
    while not(selected_genre.lower() in genres):
        print("Available genres: ", end="")
        
        for genre in genres:
            print(genre, end=", ")
            
        print("\n")

        selected_genre = input("Please select a genre: ")

    print(f"selected genre: {selected_genre.lower()}")

    # narrowing the shows
    shows_genre = []

    for show in shows:
        if selected_genre.capitalize() in show["genres"]:
            shows_genre.append(show)

    # chosing the show
    shuffle(shows_genre)
    random_show = choice(shows_genre)
    
    show_name = random_show["name"]
    show_rating = random_show["rating"]
    show_plot = random_show["summary"]

    show_plot = BeautifulSoup(show_plot, "html.parser").get_text()
    
    print(f"\nName: {show_name} \n\n⭐ Rating: {show_rating}\n\nPlot: \n\n{show_plot}\n")

main()
