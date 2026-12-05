import streamlit as st
import requests

st.set_page_config(page_title="Oak API Connection Test", page_icon="🌳")
st.title("Oak API connection test")
st.write("This is a separate test. It does not change your Animal Farm mastery app.")

try:
    oak_key = st.secrets["OAK_API_KEY"]
except Exception:
    oak_key = None

if not oak_key:
    st.error("OAK_API_KEY was not found in this app's Streamlit Secrets.")
    st.info('Add this secret in the settings for THIS test app: OAK_API_KEY = "your-key"')
    st.stop()

st.caption("Oak API key found in Streamlit Secrets. Testing authentication…")

try:
    response = requests.get(
        "https://open-api.thenational.academy/api/v1/subjects",
        headers={"Authorization": f"Bearer {oak_key}"},
        timeout=20,
    )
    if response.status_code == 200:
        data = response.json()
        st.success("Connected to Oak successfully.")
        subjects = data.get("subjects", data) if isinstance(data, dict) else data
        if isinstance(subjects, list):
            st.write(f"Oak returned {len(subjects)} subject entries.")
            st.write(subjects)
        else:
            st.json(data)
    elif response.status_code == 401:
        st.error("Oak rejected the key (401 Unauthorized). Check that the key was copied correctly into this app's Secrets.")
    else:
        st.error(f"Oak returned HTTP {response.status_code}.")
        try:
            st.json(response.json())
        except Exception:
            st.write(response.text[:1000])
except requests.RequestException as exc:
    st.error("Could not reach Oak. Check the app connection and try again.")
    st.caption(str(exc))
