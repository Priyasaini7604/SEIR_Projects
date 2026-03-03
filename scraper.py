import sys
import requests
from bs4 import BeautifulSoup


if len(sys.argv) < 2:
    print("Please provide a URL")
    sys.exit()

url = sys.argv[1]


headers = {
    "User-Agent": "Mozilla/5.0"
}


response = requests.get(url, headers=headers)

document = BeautifulSoup(response.text, "html.parser")


if document.title:
    print(document.title.get_text(strip=True))
else:
    print("No Title Found")


if document.body:
    body_text = document.body.get_text(separator=" ", strip=True)
    print(body_text)
else:
    print("No Body Found")


for tag in document.find_all("a"):
    link = tag.get("href")
    if link:
        print(link)



