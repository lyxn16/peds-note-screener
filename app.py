import os
import json
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

from prompts import SCREEN_SYSTEM_PROMPT

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.set_page_config(page_title="Pediatric Note Screener", layout="wide")
st.title("Pediatric Neurology Note Screener")

st.write("Screen clinical narratives for anxiety, depression, severity, and existing mental health care.")

note = st.text_area("Paste a clinical note", height=260)

if st.button("Screen note") and note.strip():
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        temperature=0,
        messages=[
            {"role": "system", "content": SCREEN_SYSTEM_PROMPT},
            {"role": "user", "content": f"Clinical note:\n{note}"},
        ],
    )

    raw = response.choices[0].message.content.strip()

    try:
        result = json.loads(raw)
        st.subheader("Screening Result")
        st.json(result)
    except json.JSONDecodeError:
        st.error("Model did not return valid JSON.")
        st.text(raw)