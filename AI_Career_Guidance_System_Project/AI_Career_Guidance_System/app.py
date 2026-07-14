
import streamlit as st
from model.recommendation_engine import recommend_careers

st.title("AI-Based Career Guidance System")

st.write("Enter your interests to get career recommendations")

user_input = st.text_input("Enter your interests (example: python programming data analysis)")

if st.button("Recommend Career"):
    results = recommend_careers(user_input)
    st.subheader("Recommended Careers")
    for r in results:
        st.write(r)
