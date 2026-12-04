import customtkinter as tk
import requests
import pygame
import webbrowser
from PIL import Image

pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=512)
pygame.mixer.init()
delete_sfx = pygame.mixer.Sound(
    "/Users/gushiquan/Documents/GitHub/lmsc261/Final/Audio/ESM_Clean_Interface_Buttons_32_Game_Click_Switch_UI_Classic.wav"
)
search_sfx = pygame.mixer.Sound(
    "/Users/gushiquan/Documents/GitHub/lmsc261/Final/Audio/ESM_Game_Notification_83_Coin_Blip_Select_Tap_Button.wav"
)
type_sfx = pygame.mixer.Sound(
    "/Users/gushiquan/Documents/GitHub/lmsc261/Final/Audio/SOUTHSIDE_hihat_thicc.wav"
)
backspace_sfx = pygame.mixer.Sound(
    "/Users/gushiquan/Documents/GitHub/lmsc261/Final/Audio/91V_LRB_clap_snare_club.wav"
)

tk.set_appearance_mode("light")

float_value = 1.5
tk.set_widget_scaling(float_value)  # widget dimensions and text size
tk.set_window_scaling(float_value)  # window geometry dimensions

def on_type(event): # WRONGWRONGWRONG
    if event.keysym in ("BackSpace", "Delete"):
        backspace_sfx.play()
    elif event.char or event.keysym == "space":
        type_sfx.play()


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

search_button = tk.CTkButton(root,text="Search",command=lambda: (search_sfx.play(), song_search()), fg_color=("#5707DB"), hover_color=("black"))
search_button.pack(pady=10)

output_label = tk.CTkLabel(root,text="Search Result",wraplength=200)
output_label.pack(pady=10)

artist_entry = tk.CTkEntry(root, placeholder_text="Type Aritist Name")
artist_entry.pack(pady=10)
artist_entry.bind("<KeyPress>", on_type)

result_display = tk.CTkFrame(root)
result_display.pack(pady=10)

pil_image = Image.open("/Users/gushiquan/Documents/GitHub/lmsc261/Final/Image/iTunes.jpg")
ctk_image = tk.CTkImage(light_image=pil_image, dark_image=pil_image, size=(200, 120))

image_label = tk.CTkLabel(result_display, text="", image=ctk_image)
image_label.pack(pady=10, padx=10)

clear_button = tk.CTkButton(root, text="clear", command=lambda: (delete_sfx.play(), clear_result()), fg_color=("red"), hover_color=("black"))
clear_button.pack(pady=10)

root.mainloop()