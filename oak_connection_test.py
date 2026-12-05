import streamlit as st
import requests

st.set_page_config(page_title="Oak English Key Stage Test", page_icon="🌳")
st.title("Oak English curriculum test")
st.write("This tests the English key-stage information. Your main mastery app is not changed.")

try:
    oak_key = st.secrets["OAK_API_KEY"]
except Exception:
    oak_key = None

if not oak_key:
    st.error("OAK_API_KEY was not found in this test app's Streamlit Secrets.")
    st.stop()

url = "https://open-api.thenational.academy/api/v1/subjects/english/key-stages"

try:
    response = requests.get(
        url,
        headers={"Authorization": f"Bearer {oak_key}"},
        timeout=20,
    )
    if response.status_code == 200:
        data = response.json()
        st.success("Oak returned English key-stage information.")
        st.json(data)
        st.info("Please check that KS4 appears in the results. This test does not yet select the Edexcel programme or download lesson content.")
    else:
        st.error(f"Oak returned HTTP {response.status_code}.")
        try:
            st.json(response.json())
        except Exception:
            st.write(response.text[:1000])
except requests.RequestException as exc:
    st.error("Could not reach Oak. Check the connection and try again.")
    st.caption(str(exc))
