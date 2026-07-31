import requests
from bs4 import BeautifulSoup
from PIL import Image, ImageTk
import tkinter as tk
from io import BytesIO
import time
import random


def getImageAlbum(artist: str, album: str) -> Image.Image | None:
    try:

        url = (
            f"https://itunes.apple.com/search"
            f"?term={f"{artist} {album}"}&entity=album&limit=5"
        )

        r = requests.get(url, timeout=10)
        r.raise_for_status()

        results = r.json().get("results", [])

        if not results:
            print(f"Não encontrado: {artist} - {album}")
            return Image.open("image.png")

        cover_url = results[0].get("artworkUrl100")

        if not cover_url:
            print(f"Sem capa: {artist} - {album}")
            return Image.open("image.png")

        cover_url = cover_url.replace(
            "100x100bb",
            "600x600bb"
        )

        img = requests.get(cover_url, timeout=10)
        img.raise_for_status()

        return Image.open(BytesIO(img.content))

    except requests.RequestException as e:
        print(f"Erro ao buscar capa {artist} - {album}: {e}")
        return Image.open("image.png")


# def getImageAlbum(artist: str, album: str) -> Image.Image:
#     try:

#         url = f"https://api.deezer.com/search/album?q={f'{artist} {album}'}"

#         r = requests.get(url, timeout=10)
#         r.raise_for_status()

#         results = r.json().get("data", [])

#         if not results:
#             print(f"Não encontrado: {artist} - {album}")
#             return Image.open("image.png")

#         # tenta pegar o primeiro resultado
#         album_data = results[0]

#         cover_url = album_data.get("cover_xl")

#         if not cover_url:
#             print(f"Sem capa: {artist} - {album}")
#             return Image.open("image.png")

#         img = requests.get(cover_url, timeout=10)
#         img.raise_for_status()

#         image = Image.open(BytesIO(img.content))
#         return image.resize(
#                 (600, 600),
#                 Image.Resampling.LANCZOS
#             )

#     except requests.RequestException as e:
#         print(f"Erro Deezer: {e}")
#         return Image.open("image.png")
    

def show_images_with_buttons(txt1, img1: Image.Image, txt2, img2: Image.Image):
    root = tk.Tk()
    root.title("Escolha uma imagem")

    result = {'choice': None}

    tk_img1 = ImageTk.PhotoImage(img1)
    tk_img2 = ImageTk.PhotoImage(img2)

    # Funções de clique
    def choose_img1():
        result['choice'] = '1'
        root.destroy()

    def choose_img2():
        result['choice'] = '2'
        root.destroy()

    # Layout
    frame1 = tk.Frame(root)
    frame1.pack(side="left", padx=10, pady=10)

    label1 = tk.Label(frame1, image=tk_img1)
    label1.pack()
    btn1 = tk.Button(frame1, text=txt1, command=choose_img1)
    btn1.pack()

    frame2 = tk.Frame(root)
    frame2.pack(side="right", padx=10, pady=10)

    label2 = tk.Label(frame2, image=tk_img2)
    label2.pack()
    btn2 = tk.Button(frame2, text=txt2, command=choose_img2)
    btn2.pack()

    root.mainloop()

    return result['choice']

# Example usage:
#show_album_cover("https://www.last.fm/music/The+Cranberries/Everybody+Else+Is+Doing+It,+So+Why+Can't+We?/")
# getImageAlbum("Pouso", "zimbra")
# getImageAlbum("In My Room", "Frank Ocean")
