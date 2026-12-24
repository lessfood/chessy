import requests

pieces = ["b", "k", "p", "q", "r", "n"]

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}
for piece in pieces:

    theme = "neo"
    size = 100

    # black pieces
    url = f"https://images.chesscomfiles.com/chess-themes/pieces/{theme}/{size}/b{piece}.png"
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()  # Raises an error if the download failed (e.g., 403 or 404)


    with open(f"assets/b{piece}.png", "wb") as file:
        file.write(response.content)

    # white pieces
    url = f"https://images.chesscomfiles.com/chess-themes/pieces/{theme}/{size}/w{piece}.png"
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()  # Raises an error if the download failed (e.g., 403 or 404)
    
    with open(f"assets/w{piece}.png", "wb") as file:
        file.write(response.content)