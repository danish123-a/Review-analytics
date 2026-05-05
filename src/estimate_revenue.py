import requests
from bs4 import BeautifulSoup
import pandas as pd
import re
import os

ASINS = [
    'YOUR_ASIN',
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

def get_monthly_revenue(asin):
    url = f'https://www.amazon.com/dp/{asin}'
    resp = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(resp.text, 'html.parser')
    # Try to extract price
    price_tag = soup.find('span', {'class': 'a-offscreen'})
    price = None
    if price_tag:
        price_str = price_tag.text.replace('$', '').replace(',', '').strip()
        try:
            price = float(price_str)
        except:
            price = None
    # Try to extract BSR (Best Seller Rank)
    bsr_tag = soup.find('span', string=re.compile(r'#\d+[\,\d]* in '))
    bsr = None
    if bsr_tag:
        bsr_text = bsr_tag.text
        bsr = int(re.sub(r'[^\d]', '', bsr_text.split('in')[0]))
    # Estimate sales using a rough formula (BSR to sales is category-dependent; this is a placeholder)
    if bsr:
        estimated_sales = max(1000 - bsr // 10, 10)  # Placeholder formula
    else:
        estimated_sales = 100  # Fallback
    if price:
        revenue = estimated_sales * price * 30  # 30 days
    else:
        revenue = None
    return {'asin': asin, 'price': price, 'bsr': bsr, 'monthly_revenue': revenue}

def main():
    results = []
    for asin in ASINS:
        print(f'Estimating revenue for {asin}')
        res = get_monthly_revenue(asin)
        results.append(res)
    df = pd.DataFrame(results)
    df.to_excel(f'{DATA_DIR}/monthly_revenue_estimates.xlsx', index=False)
    print('Monthly revenue estimates saved.')

if __name__ == '__main__':
    main()
