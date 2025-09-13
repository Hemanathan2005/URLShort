import streamlit as st
import requests

st.title("🔗 Simple URL Shortener")

url = st.text_input("Enter the long URL")

if st.button("Shorten"):
    if url:
        res = requests.post("http://localhost:5000/shorten", json={"url": url})
        if res.status_code == 200:
            st.success("Short URL:")
            st.code(res.json()["short_url"])
        else:
            st.error("Error shortening URL")
