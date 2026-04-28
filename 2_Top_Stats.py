import streamlit as st
import requests
import pandas as pd
import sys
sys.path.append('utils')

API_KEY = "108e1a01edmsh3ff911d353c8307p112513jsn9cfa443880ef"
BASE_URL = "https://cricbuzz-cricket.p.rapidapi.com"
HEADERS = {
    "x-rapidapi-key": API_KEY,
    "x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
}

st.set_page_config(page_title="Top Stats", page_icon="📊", layout="wide")
st.title("📊 Top Player Statistics")
st.markdown("---")

col1, col2 = st.columns(2)
with col1:
    stat_type = st.selectbox("Select Stat Type", ["batting", "bowling"])
with col2:
    match_format = st.selectbox("Select Format", 
                                ["TEST", "ODI", "T20I"])

format_map = {"TEST": "1", "ODI": "2", "T20I": "3"}

try:
    url = f"{BASE_URL}/stats/v1/rankings/{stat_type}"
    params = {"formatType": format_map[match_format]}
    response = requests.get(url, headers=HEADERS, params=params)

    if response.status_code == 200 and response.text:
        data = response.json()
        rankings = data.get('rank', [])

        if rankings:
            st.subheader(f"🏆 Top {stat_type.capitalize()} Rankings"
                        f" - {match_format}")

            rows = []
            for player in rankings[:20]:
                rows.append({
                    "Rank": player.get('rank', ''),
                    "Player": player.get('name', ''),
                    "Country": player.get('country', ''),
                    "Rating": player.get('rating', ''),
                })

            df = pd.DataFrame(rows)
            st.dataframe(df, use_container_width=True, hide_index=True)

            st.markdown("---")
            st.subheader("🥇 Top 3 Players")
            cols = st.columns(3)
            medals = ["🥇", "🥈", "🥉"]

            for i, col in enumerate(cols):
                if i < len(rows):
                    with col:
                        st.metric(
                            label=f"{medals[i]} {rows[i]['Player']}",
                            value=f"Rating: {rows[i]['Rating']}",
                            delta=rows[i]['Country']
                        )
        else:
            st.warning("No rankings data found.")
    else:
        # Fallback - show from recent matches data
        st.info("Rankings not available. Showing match data from database.")

        import mysql.connector
        from db_connection import get_connection

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT t.team_name, COUNT(*) as matches 
            FROM matches m
            JOIN teams t ON m.team1_id = t.team_id
            GROUP BY t.team_name
            ORDER BY matches DESC
        """)
        rows = cursor.fetchall()
        df = pd.DataFrame(rows, columns=["Team", "Matches"])
        st.dataframe(df, use_container_width=True, hide_index=True)
        conn.close()

except Exception as e:
    st.error(f"Error: {e}")