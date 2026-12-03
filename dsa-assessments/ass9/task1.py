import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0"}


def extract_headers(url):
    soup = BeautifulSoup(requests.get(url, headers=HEADERS).text, "html.parser")
    return [(h.name, h.get_text(" ", strip=True)) for h in soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"])]


url = input().strip()
if not url.startswith("http"):
    url = "https://" + url

for tag, text in extract_headers(url):
    print(tag, text)