import pandas as pd

from Tools.search import search

url = "https://www.data.gouv.fr/fr/datasets/r/3311eb74-5040-4e23-8291-17f38e55b985" 
df = pd.read_csv(url, delimiter=';')

def test_search():
    assert search('Medal_type')==df[df['Medal_type']=='Silver Medal']


