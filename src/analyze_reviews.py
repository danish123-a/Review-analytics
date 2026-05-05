import pandas as pd
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import CountVectorizer
import os
import glob

nltk.download('stopwords')
DATA_DIR = '../data'

# Load all review files
def load_all_reviews():
    files = glob.glob(f'{DATA_DIR}/*_reviews.xlsx')
    all_reviews = []
    for file in files:
        df = pd.read_excel(file)
        df['asin'] = os.path.basename(file).split('_')[0]
        all_reviews.append(df)
    return pd.concat(all_reviews, ignore_index=True)

def extract_key_criteria(reviews_df, top_n=10):
    stop_words = set(stopwords.words('english'))
    reviews_text = reviews_df['body'].astype(str).tolist()
    vectorizer = CountVectorizer(stop_words=stop_words, max_features=1000)
    X = vectorizer.fit_transform(reviews_text)
    word_counts = X.sum(axis=0).A1
    vocab = vectorizer.get_feature_names_out()
    keywords = pd.Series(word_counts, index=vocab).sort_values(ascending=False)
    return keywords.head(top_n)

if __name__ == '__main__':
    reviews_df = load_all_reviews()
    key_criteria = extract_key_criteria(reviews_df)
    key_criteria.to_excel(f'{DATA_DIR}/key_purchase_criteria.xlsx')
    print('Top purchase criteria saved to key_purchase_criteria.xlsx')
