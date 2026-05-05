# Step-by-step Amazon Review Analytics

## 1. Scrape Reviews
- Edit `src/scrape_reviews.py` to add your ASIN and 9 competitors.
- Run: `python src/scrape_reviews.py`
- Output: Excel files in `data/` for each listing.

## 2. Analyze Reviews
- Run: `python src/analyze_reviews.py`
- Output: `key_purchase_criteria.xlsx` in `data/` (top keywords from reviews).

## 3. Estimate Monthly Revenue
- Edit `src/estimate_revenue.py` to use your ASINs.
- Run: `python src/estimate_revenue.py`
- Output: `monthly_revenue_estimates.xlsx` in `data/`.

## 4. Review Results
- Open the Excel files in `data/` for insights.

---

**Note:**
- You may need to update ASINs and adjust scraping logic for your specific products/category.
- For more accurate sales estimates, use a third-party Amazon sales estimator or API.
- Respect Amazon's terms of service when scraping.
