import customtkinter as tk
import requests

def song_search():
    queries = {
        "term": artist_entry.get,
        "media": music,
        "entity": song,
        "limit": limit_menu.get
    }

    response = requests.get("https://itunes.apple.com/search, params=queris, timeout=10")
    data = response.json()

    for song in data["results"]:
        song_name song["trackName"]:
        display = ""
        display = display + song_name + "\n"
    output_lable.configure(text=result)



root = tk.CTk()
root.title("Song Search")

root.geometry("550x600")

artist_entry = tk.CTkEntry(root, placeholder_text="flume")
budget_entry.pack(pady=10)

limit_menu = tk.CTkComboBox(root, values=5)
limit_menu.pack(pady=10)

search_button = tk.CTkButton(root, text="Search", command=song_search)
submit_button.pack(pady=10)

output_lable = tk.CtkLabel(root, text="Search Result", wraplength=400)
output_lable.pack(pady=10)

root.mainloop()
