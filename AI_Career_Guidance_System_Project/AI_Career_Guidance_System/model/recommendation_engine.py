
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

data = pd.read_csv("data/careers.csv")

vectorizer = TfidfVectorizer()
career_vectors = vectorizer.fit_transform(data['skills'])

def recommend_careers(user_input):
    user_vector = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vector, career_vectors)
    scores = similarity[0]
    top = scores.argsort()[-3:][::-1]
    return data.iloc[top]['career_name'].tolist()
