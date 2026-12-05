import customtkinter as tk
import requests
import pygame
import webbrowser
from PIL import Image


# setting up audio
pygame.mixer.pre_init(frequency=44100, size=16, channels=3, buffer=256)
pygame.mixer.init()
delete_sfx = pygame.mixer.Sound(
    "/Users/gushiquan/Documents/GitHub/lmsc261/Final/Audio/ELI_bass_oneshot_lunch_E.wav"
)
search_sfx = pygame.mixer.Sound(
    "/Users/gushiquan/Documents/GitHub/lmsc261/Final/Audio/ATYYA_BassGrowl_F_03_Wet.wav"
)


backspace_sfx1 = pygame.mixer.Sound(
    "/Users/gushiquan/Documents/GitHub/lmsc261/Final/Audio/SOUTHSIDE_hihat_thicc.wav"
)
type_sfx1 = pygame.mixer.Sound(
    "/Users/gushiquan/Documents/GitHub/lmsc261/Final/Audio/91V_LRB_clap_snare_club.wav"
)
space_sfx1 = pygame.mixer.Sound(
    "/Users/gushiquan/Documents/GitHub/lmsc261/Final/Audio/OSS_T2S_kick_quick_heavy.wav"
)

backspace_sfx2 = pygame.mixer.Sound(
    "/Users/gushiquan/Documents/GitHub/lmsc261/Final/Audio/MARS_909_open_hat_smooth.wav"
)
type_sfx2 = pygame.mixer.Sound(
    "/Users/gushiquan/Documents/GitHub/lmsc261/Final/Audio/MARS_909_clap_warm_hi_mid.wav"
)
space_sfx2 = pygame.mixer.Sound(
    "/Users/gushiquan/Documents/GitHub/lmsc261/Final/Audio/MARS_909_kick_color_fat_medium_hi_drive.wav"
)


# initialize drum sound
type_sfx = type_sfx1
space_sfx = space_sfx1
backspace_sfx = backspace_sfx1

# setting up the first bank
drum_bank = 1

# swtich image and drum bank
def switch_bank(event):
    global drum_bank, type_sfx, space_sfx, backspace_sfx
    if drum_bank == 1:
        type_sfx = type_sfx2
        space_sfx = space_sfx2
        backspace_sfx = backspace_sfx2
        image_label.configure(image=ctk_image2)
        drum_bank = 2

    else:
        type_sfx = type_sfx1
        space_sfx = space_sfx1
        backspace_sfx = backspace_sfx1
        image_label.configure(image=ctk_image)
        drum_bank = 1


# Theme
tk.set_appearance_mode("light")


# Scaling
float_value = 2
tk.set_widget_scaling(float_value)
tk.set_window_scaling(float_value)


# differentiate sFx for backspace, space and other
def on_type(event):
    if event.keysym in ("BackSpace", "Delete"):
        backspace_sfx.play()
    elif event.keysym =="space":
        space_sfx.play()
    elif event.char:
        type_sfx.play()
    

# searching the song through iTune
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


# clear the search result
def clear_result():
    output_label.configure(text="")
    artist_entry.delete(0, "end")
    response = requests.get("https://itunes.apple.com/search",params=queries)
    data = response.json()
    display = ""


# Title
root = tk.CTk()
root.title("Song Searching Machine")

# Seacrch Bar
artist_entry = tk.CTkEntry(root, placeholder_text="Type Aritist Name")
artist_entry.pack(pady=10)
artist_entry.bind("<KeyPress>", on_type)

# Search Button
search_button = tk.CTkButton(root,text="Search",command=lambda: (search_sfx.play(), song_search()), fg_color=("#5707DB"), hover_color=("black"))
search_button.pack(pady=10)

# Output (Song detail)
output_label = tk.CTkLabel(root,text="Search Result",wraplength=200)
output_label.pack(pady=10)

# Images
result_display = tk.CTkFrame(root)
result_display.pack(pady=10)

pil_image = Image.open("/Users/gushiquan/Documents/GitHub/lmsc261/Final/Image/iTunes.jpg")
ctk_image = tk.CTkImage(light_image=pil_image, dark_image=pil_image, size=(200, 120))
pil_image2 = Image.open("/Users/gushiquan/Documents/GitHub/lmsc261/Final/Image/03V4ppjO1nGVWdq8KxdyNaB-5..v1569484412.png")
ctk_image2 = tk.CTkImage(light_image=pil_image2, dark_image=pil_image2, size=(200, 120))

image_label = tk.CTkLabel(result_display, text="", image=ctk_image)
image_label.pack(pady=10, padx=10)

# When click image, switch bank
image_label.bind("<Button-1>", switch_bank)

# clear botton
clear_button = tk.CTkButton(root, text="clear", command=lambda: (delete_sfx.play(), clear_result()), fg_color=("red"), hover_color=("black"))
clear_button.pack(pady=10)

root.mainloop()