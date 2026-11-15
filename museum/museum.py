import requests
import json

url = "https://api.artic.edu/api/v1/artworks/search?q=cats"
search_term = input("What would you like to search? ")
min_year = int(input("What's the minimum year you'd like to search? "))
max_year = int(input("What's the maximum year you'd like to search? "))

def format_and_print(data, min, max): # data param should be a dict
    art_data = data['data']

    for d in art_data:
        year = d['data_start']

        if(min_year <= year <= max_year):
            title = d['title']
            artist = d['artist_display']
            date = d['date_display']

            print(f"{title} is  by {artist} which was displayed on {date}")
            # get values here

headers = {
    "AIC-User-Agent": "museum-crawler (agu2@berklee.edu)",
    "User-Agent": "museum-crawler (agu2@berklee.edu)",
} 

params = { 
	'q' : 'cats', 
	'fields' : "title,artist_display,date_display" # no spaces here
}

# retrieve user input for title and year range.
response = requests.get("https://api.artic.edu/api/v1/artworks", params=params, headers=headers)

data = response.json()
print()
format_and_print(data, min, max)