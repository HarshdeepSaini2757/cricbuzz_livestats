import streamlit as st
import requests
import sys
sys.path.append('utils')
from db_connection import get_connection

API_KEY = "108e1a01edmsh3ff911d353c8307p112513jsn9cfa443880ef"
BASE_URL = "https://cricbuzz-cricket.p.rapidapi.com"
HEADERS = {
    "x-rapidapi-key": API_KEY,
    "x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
}

st.set_page_config(page_title="Live Matches", page_icon="🏏", layout="wide")
st.title("🏏 Live Cricket Matches")
st.markdown("---")

match_type = st.selectbox("Select Match Type", 
                          ["live", "recent", "upcoming"])

if st.button("🔄 Refresh Matches"):
    st.rerun()

try:
    url = f"{BASE_URL}/matches/v1/{match_type}"
    response = requests.get(url, headers=HEADERS)
    data = response.json()

    total_matches = 0

    for type_match in data.get('typeMatches', []):
        match_category = type_match.get('matchType', '')
        series_matches = type_match.get('seriesMatches', [])

        for series in series_matches:
            series_data = series.get('seriesAdWrapper', {})
            if not series_data:
                continue

            series_name = series_data.get('seriesName', '')
            matches = series_data.get('matches', [])

            if matches:
                st.subheader(f"📌 {series_name}")

            for match in matches:
                match_info = match.get('matchInfo', {})
                match_score = match.get('matchScore', {})

                team1 = match_info.get('team1', {})
                team2 = match_info.get('team2', {})
                venue = match_info.get('venueInfo', {})
                status = match_info.get('status', 'N/A')
                state = match_info.get('state', '')
                match_format = match_info.get('matchFormat', '')

                # Score display
                team1_score = match_score.get('team1Score', {})
                team2_score = match_score.get('team2Score', {})

                def format_score(score):
                    if not score:
                        return "Yet to bat"
                    inngs = score.get('inngs1', {})
                    runs = inngs.get('runs', 0)
                    wickets = inngs.get('wickets', 0)
                    overs = inngs.get('overs', 0)
                    return f"{runs}/{wickets} ({overs} ov)"

                with st.container():
                    col1, col2, col3 = st.columns([2, 2, 2])

                    with col1:
                        st.markdown(f"**🏏 {team1.get('teamName', '')}**")
                        st.markdown(f"Score: `{format_score(team1_score)}`")

                    with col2:
                        st.markdown(f"**🏏 {team2.get('teamName', '')}**")
                        st.markdown(f"Score: `{format_score(team2_score)}`")

                    with col3:
                        if state == 'In Progress':
                            st.success(f"🟢 {status}")
                        elif state == 'Complete':
                            st.info(f"✅ {status}")
                        else:
                            st.warning(f"🕐 {status}")
                        st.caption(f"📍 {venue.get('ground','')}, "
                                  f"{venue.get('city','')}")
                        st.caption(f"Format: {match_format} | "
                                  f"Type: {match_category}")

                st.markdown("---")
                total_matches += 1

    st.sidebar.metric("Total Matches", total_matches)

except Exception as e:
    st.error(f"Error fetching data: {e}")