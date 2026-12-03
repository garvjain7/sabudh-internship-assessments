import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin

HEADERS = {"User-Agent": "Mozilla/5.0"}


def extract_links(url):
    soup = BeautifulSoup(requests.get(url, headers=HEADERS).text, "html.parser")
    rows = [
        (a.get_text(" ", strip=True), urljoin(url, a["href"]))
        for a in soup.find_all("a", href=True)
    ]
    df = pd.DataFrame(rows, columns=["hyperlink tag", "link"])
    df.insert(0, "sl.no", range(1, len(df) + 1))
    return df


url = input().strip()
print(extract_links(url).to_string(index=False))