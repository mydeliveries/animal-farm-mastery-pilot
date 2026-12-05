import streamlit as st
import requests

st.set_page_config(page_title="Oak Edexcel Year 10 Test", page_icon="🌳")
st.title("Oak English — Edexcel Year 10 test")
st.write("Checking whether Oak provides a Year 10 English Edexcel sequence. Your main mastery app is not changed.")

try:
    oak_key = st.secrets["OAK_API_KEY"]
except Exception:
    oak_key = None

if not oak_key:
    st.error("OAK_API_KEY was not found in this test app's Streamlit Secrets.")
    st.stop()

url = "https://open-api.thenational.academy/api/v1/sequences/english-secondary-edexcel/units"
st.caption("Request: english-secondary-edexcel, Year 10")

try:
    response = requests.get(
        url,
        headers={"Authorization": f"Bearer {oak_key}"},
        params={"year": 10},
        timeout=30,
    )
    st.write(f"HTTP status: {response.status_code}")
    try:
        data = response.json()
    except Exception:
        data = {"response_text": response.text[:3000]}

    if response.status_code == 200:
        st.success("Oak returned a response for the Edexcel Year 10 English sequence.")
        st.json(data)
        st.info("Please check whether the response contains Year 10 units. We will verify the returned titles and lesson coverage before using them.")
    elif response.status_code == 404:
        st.warning("Oak did not find this exact sequence slug. This does not prove Edexcel content is unavailable; we must check the sequence identifiers before concluding.")
        st.json(data)
    else:
        st.error(f"Oak returned HTTP {response.status_code}.")
        st.json(data)
except requests.RequestException as exc:
    st.error("Could not reach Oak.")
    st.caption(str(exc))
