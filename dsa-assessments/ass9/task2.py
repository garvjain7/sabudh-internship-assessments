import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0", "Accept-Language": "en-US,en;q=0.9"}


def get_soup(url):
    return BeautifulSoup(requests.get(url, headers=HEADERS).text, "html.parser")


def scrape_movie(url, n_reviews=3):
    base = url.split("?")[0].rstrip("/")
    story = get_soup(base + "/").select_one('[data-testid="storyline-plot-summary"]')
    reviews = get_soup(base + "/reviews/").select("div.ipc-html-content-inner-div, div.text.show-more__control")
    return (
        story.get_text(" ", strip=True) if story else "",
        [r.get_text(" ", strip=True) for r in reviews[:n_reviews]],
    )


url = input().strip()
storyline, reviews = scrape_movie(url)

print("Storyline:", storyline)
for i, review in enumerate(reviews, 1):
    print(f"Review {i}:", review)