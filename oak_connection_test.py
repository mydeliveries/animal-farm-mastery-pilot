import streamlit as st
import requests
import time

st.set_page_config(page_title="Oak — Animal Farm lesson summaries test", layout="wide")
st.title("Oak — Animal Farm lesson summaries test")
st.write(
    "This test retrieves the Oak lesson summary for each of the 26 lessons "
    "in the confirmed Year 10 Edexcel Animal Farm unit. It does not change "
    "your main mastery app."
)

UNIT_SLUG = "modern-text-first-study-5140"
LESSONS = [
    ("analysis-of-the-pigs-and-power", "Essay writing: selecting and exploring quotes from 'Animal Farm'"),
    ("chapter-10-full-circle", "'Animal Farm': reading Chapter 10 and considering the novella's structure"),
    ("chapter-1-old-majors-speech", "'Animal Farm': reading and discussing Chapter 1"),
    ("chapter-2-rebellion", "'Animal Farm': reading Chapter 2 and exploring the three pigs"),
    ("chapter-3-milk-and-apples", "'Animal Farm': reading and discussing Chapter 3"),
    ("chapter-4-battle-of-the-cowshed", "'Animal Farm': reading Chapter 4 and considering Snowball as a leader"),
    ("chapter-5-snowballs-expulsion", "'Animal Farm': reading Chapter 5 and Napoleon's rise to power"),
    ("chapter-6-working-like-slaves", "'Animal Farm': reading and discussing Chapter 6"),
    ("chapter-7-terror", "'Animal Farm': reading Chapter 7 and Napoleon's culture of fear"),
    ("chapter-8-the-battle-of-the-windmill", "'Animal Farm': reading Chapter 8 and the pigs' corruption"),
    ("chapter-9-boxer-is-betrayed", "'Animal Farm': reading Chapter 9 and exploring the character Boxer"),
    ("comparing-the-pigs", "Comparing the presentations of the different pigs in 'Animal Farm'"),
    ("evaluating-and-improving-model-essays", "Evaluating and improving model essays on 'Animal Farm'"),
    ("exploring-orwells-purpose", "'Animal Farm': exploring Orwell's influences and purpose"),
    ("introductions-and-conclusions", "Essay writing: creating introductions and conclusions on 'Animal Farm'"),
    ("methods-of-control-and-leadership", "Exploring the different methods of control and leadership in 'Animal Farm'"),
    ("orwells-use-of-structure-and-style", "Animal Farm: Orwell’s structural and stylistic choices"),
    ("planning-an-animal-farm-essay", "Planning an 'Animal Farm' Essay"),
    ("revising-and-editing-essays", "Revising and editing 'Animal farm' essays"),
    ("symbolism-in-animal-farm", "Symbolism in 'Animal Farm'"),
    ("the-pigs-and-the-power-of-rhetoric", "Animal Farm: the pigs and the power of rhetoric"),
    ("tracking-events-and-characters", "Tracking important events and characters in 'Animal Farm'"),
    ("unpacking-questions-and-writing-thesis-statements", "Essay writing: unpacking questions and writing theses on 'Animal Farm'"),
    ("using-context-effectively", "Using context effectively in 'Animal Farm' essays"),
    ("whos-who-in-animal-farm", "The characters in 'Animal Farm' and who they represent"),
    ("writing-an-animal-farm-essay", "Planning and writing an 'Animal Farm' essay"),
]

if "OAK_API_KEY" not in st.secrets:
    st.error("OAK_API_KEY is missing from this test app's Streamlit Secrets.")
    st.info("Add your Oak API key in this app's Settings → Secrets. Do not paste it into the code.")
    st.stop()

headers = {"Authorization": f"Bearer {st.secrets['OAK_API_KEY']}"}
base_url = "https://open-api.thenational.academy/api/v1"

if st.button("Retrieve all 26 lesson summaries", type="primary"):
    results = []
    progress = st.progress(0)
    status = st.empty()

    for index, (slug, title) in enumerate(LESSONS, start=1):
        status.write(f"Requesting lesson {index} of {len(LESSONS)}: {title}")
        try:
            response = requests.get(
                f"{base_url}/lessons/{slug}/summary",
                headers=headers,
                timeout=30,
            )
            try:
                payload = response.json()
            except ValueError:
                payload = {"raw_response": response.text[:1000]}

            results.append({
                "slug": slug,
                "title": title,
                "status": response.status_code,
                "data": payload,
            })
        except requests.RequestException as exc:
            results.append({
                "slug": slug,
                "title": title,
                "status": "REQUEST ERROR",
                "data": {"error": str(exc)},
            })

        progress.progress(index / len(LESSONS))
        time.sleep(0.15)

    st.session_state["oak_summary_results"] = results
    status.success("Finished requesting the 26 lesson summaries.")

if "oak_summary_results" in st.session_state:
    results = st.session_state["oak_summary_results"]
    successful = sum(1 for item in results if item["status"] == 200)
    st.subheader("Results")
    st.write(f"**Successful:** {successful} of {len(results)}")
    st.write(f"**Other responses:** {len(results) - successful} of {len(results)}")

    for item in results:
        with st.expander(f"{item['status']} — {item['title']}"):
            st.caption(f"Lesson slug: {item['slug']}")
            st.json(item["data"])

    st.download_button(
        "Download results as JSON",
        data=__import__("json").dumps(results, ensure_ascii=False, indent=2),
        file_name="oak_animal_farm_lesson_summaries_test.json",
        mime="application/json",
    )
