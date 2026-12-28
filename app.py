from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Mini Block City Adventures", layout="wide")
game = (Path(__file__).parent / "MiniBlockCity.html").read_text(encoding="utf-8")
st.iframe(game, height=700)
