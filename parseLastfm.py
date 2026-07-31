import requests
from bs4 import BeautifulSoup
from PIL import Image, ImageTk
import tkinter as tk
from io import BytesIO
import matplotlib.pyplot as plt
from matplotlib.widgets import Button

def getImageAlbum(nameAlb: str, nameArt: str):
    
    nameAlb = nameAlb.replace(' ', '+')
    nameArt = nameArt.replace(' ', '+')
    url = "https://www.last.fm/music"
    url = '/'.join([url, nameArt, nameAlb])
    print(url)
    # Fetch HTML content
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')

    # Find the div with the album image
    album_div = soup.find('div', class_='album-overview-cover-art js-focus-controls-container')
    if not album_div:
        print("Album cover not found.")
        return Image.open("image.png")
        return

    # Find the image tag inside
    img_tag = album_div.find('img')
    if not img_tag or 'src' not in img_tag.attrs:
        print("Image tag or src not found.")
        return Image.open("image.png")
    
    # Download and show the image
    image_url = img_tag['src']
    #print(f"Found image URL: {image_url}")
    img_data = requests.get(image_url).content
    try:
        image = Image.open(BytesIO(img_data))
    except:
        image = Image.open("image.png")
    
    return image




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
