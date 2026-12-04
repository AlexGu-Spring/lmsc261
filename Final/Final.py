import customtkinter as tk
import requests
import webbrowser

#webbrowser.get("chrome").open("https://itunes.apple.com/search")

tk.set_appearance_mode("light")

float_value = 3
tk.set_widget_scaling(float_value)  # widget dimensions and text size
tk.set_window_scaling(float_value)  # window geometry dimensions

def song_search():
    #clear_result()
    queries = {
        "term": artist_entry.get(),
        "media": "music",
        "entity": "song",
        "limit": 5
    }

    response = requests.get("https://itunes.apple.com/search",params=queries)
    data = response.json()
    display = ""

    for song in data["results"]:
        song_name = song["trackName"]
        display = display + song_name + "\n"

    output_label.configure(text=display)

def clear_result():
    output_label.configure(text="")
    response = requests.get("https://itunes.apple.com/search",params=queries)
    data = response.json()
    display = ""

root = tk.CTk()
root.title("Song Search")
root.geometry("550x600")

artist_entry = tk.CTkEntry(root, placeholder_text="Type Aritist Name")
artist_entry.pack(pady=10)

search_button = tk.CTkButton(root,text="Search",command=song_search, fg_color=("black"))
search_button.pack(pady=10)

output_label = tk.CTkLabel(root,text="Search Result",wraplength=200)
output_label.pack(pady=10)

#result_display = tk.CTkFrame(root)
#result_display.pack(pady=10)

clear_button = tk.CTkButton(root, text="clear", command=clear_result, fg_color=("red"))
clear_button.pack(pady=10)

root.mainloop()