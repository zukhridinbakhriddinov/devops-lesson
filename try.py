import webbrowser
import time

URL = "https://www.google.com/url?sa=t&source=web&rct=j&url=https%3A%2F%2Fwww.tenstickers.de%2Faufkleber%2Ftroll-face-sticker-8744%3Fsrsltid%3DAfmBOorMWwxjDIrJfihvbWixAU91pAD8h5e-gd1zlK6mhQhrJm-xqnTp&ved=0CBYQjRxqFwoTCKCX8ZPBqZQDFQAAAAAdAAAAABA0&opi=89978449"
for i in range(5):
    webbrowser.open(URL)

time.sleep(30)