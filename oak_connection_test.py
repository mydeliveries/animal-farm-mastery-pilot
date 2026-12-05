import streamlit as st
import requests

st.set_page_config(page_title="Oak Animal Farm lesson list", page_icon="🌳")
st.title("Oak — Animal Farm lesson list test")
st.write("This checks the lessons inside the confirmed Year 10 Edexcel Animal Farm unit. Your main mastery app is not changed.")

try:
    oak_key = st.secrets["OAK_API_KEY"]
except Exception:
    oak_key = None

if not oak_key:
    st.error("OAK_API_KEY was not found in this test app's Streamlit Secrets.")
    st.stop()

url = "https://open-api.thenational.academy/api/v1/key-stages/ks4/subject/english/lessons"
params = {
    "unit": "modern-text-first-study-5140",
    "year": 10,
    "limit": 100,
    "offset": 0
}

st.caption("Requesting Year 10 KS4 English lessons filtered to the Animal Farm unit.")

try:
    response = requests.get(
        url,
        headers={"Authorization": f"Bearer {oak_key}"},
        params=params,
        timeout=30
    )
    st.write(f"HTTP status: {response.status_code}")
    try:
        data = response.json()
    except Exception:
        data = {"response_text": response.text[:3000]}

    if response.status_code == 200:
        st.success("Oak returned a response for the Animal Farm lesson list.")
        st.json(data)
        st.info("Please check the lesson titles and count against your 26-lesson assessment bank. This is a comparison test only.")
    else:
        st.error(f"Oak returned HTTP {response.status_code}.")
        st.json(data)
        st.caption("An error here does not mean the unit is unavailable; we can check the endpoint's exact filters in the Oak Playground.")
except requests.RequestException as exc:
    st.error("Could not reach Oak.")
    st.caption(str(exc))
