import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import os

# List your ASINs (Amazon Standard Identification Numbers) here
ASINS = [
    'YOUR_ASIN',  # Replace with your own listing's ASIN
    # Add 9 competitor ASINs below
    'COMPETITOR_ASIN_1',
    'COMPETITOR_ASIN_2',
    'COMPETITOR_ASIN_3',
    'COMPETITOR_ASIN_4',
    'COMPETITOR_ASIN_5',
    'COMPETITOR_ASIN_6',
    'COMPETITOR_ASIN_7',
    'COMPETITOR_ASIN_8',
    'COMPETITOR_ASIN_9',
]

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.93 Safari/537.36',
    'Accept-Language': 'en-US, en;q=0.5'
}

DATA_DIR = '../data'
os.makedirs(DATA_DIR, exist_ok=True)

def scrape_reviews(asin, max_reviews=1000):
    reviews = []
    page = 1
    while len(reviews) < max_reviews:
        url = f'https://www.amazon.com/product-reviews/{asin}/?pageNumber={page}'
        resp = requests.get(url, headers=HEADERS)
        soup = BeautifulSoup(resp.text, 'html.parser')
        review_blocks = soup.find_all('div', {'data-hook': 'review'})
        if not review_blocks:
            break
        for block in review_blocks:
            title = block.find('a', {'data-hook': 'review-title'})
            body = block.find('span', {'data-hook': 'review-body'})
            rating = block.find('i', {'data-hook': 'review-star-rating'})
            if title and body and rating:
                reviews.append({
                    'title': title.text.strip(),
                    'body': body.text.strip(),
                    'rating': float(rating.text.split()[0])
                })
            if len(reviews) >= max_reviews:
                break
        page += 1
        time.sleep(1)  # Be polite to Amazon
    return reviews

def save_reviews(asin, reviews):
    df = pd.DataFrame(reviews)
    df.to_excel(f'{DATA_DIR}/{asin}_reviews.xlsx', index=False)

if __name__ == '__main__':
    for asin in ASINS:
        print(f'Scraping reviews for ASIN: {asin}')
        reviews = scrape_reviews(asin)
        save_reviews(asin, reviews)
        print(f'Saved {len(reviews)} reviews for {asin}')
