from io import StringIO

import requests
import pandas as pd

HEADERS = {"User-Agent": "Mozilla/5.0"}


def scrape_table(url, out_file):
    html = requests.get(url, headers=HEADERS).text
    df = pd.read_html(StringIO(html))[0]
    df.to_csv(out_file, index=False)
    return df


url = input().strip()
scrape_table(url, "table.csv")