import streamlit as st
import pandas as pd
import sys
sys.path.append('utils')
from db_connection import get_connection

st.set_page_config(page_title="CRUD Operations", page_icon="🛠", layout="wide")
st.title("🛠 CRUD Operations")
st.markdown("---")

operation = st.sidebar.radio("Select Operation", 
                              ["➕ Add Player", 
                               "📋 View Players", 
                               "✏️ Update Player", 
                               "🗑️ Delete Player"])

# ── ADD PLAYER ──
if operation == "➕ Add Player":
    st.subheader("➕ Add New Player")

    col1, col2 = st.columns(2)
    with col1:
        full_name = st.text_input("Full Name")
        playing_role = st.selectbox("Playing Role", 
                                    ["Batsman", "Bowler", 
                                     "All-rounder", "Wicket-keeper"])
        batting_style = st.selectbox("Batting Style", 
                                     ["Right-hand bat", "Left-hand bat"])
    with col2:
        bowling_style = st.text_input("Bowling Style", 
                                      placeholder="e.g. Right-arm fast")
        team_id = st.number_input("Team ID", min_value=1, step=1)

    if st.button("➕ Add Player"):
        if full_name:
            try:
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO players 
                    (full_name, team_id, playing_role, 
                     batting_style, bowling_style)
                    VALUES (%s, %s, %s, %s, %s)
                """, (full_name, team_id, playing_role, 
                      batting_style, bowling_style))
                conn.commit()
                st.success(f"✅ Player '{full_name}' added successfully!")
                conn.close()
            except Exception as e:
                st.error(f"❌ Error: {e}")
        else:
            st.warning("⚠️ Please enter player name!")

# ── VIEW PLAYERS ──
elif operation == "📋 View Players":
    st.subheader("📋 All Players")

    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT p.player_id, p.full_name, t.team_name,
                   p.playing_role, p.batting_style, p.bowling_style
            FROM players p
            LEFT JOIN teams t ON p.team_id = t.team_id
            ORDER BY p.player_id DESC
        """)
        rows = cursor.fetchall()
        columns = ["ID", "Name", "Team", "Role", 
                   "Batting Style", "Bowling Style"]
        df = pd.DataFrame(rows, columns=columns)

        if df.empty:
            st.info("No players found. Add some players first!")
        else:
            st.success(f"✅ Total Players: {len(df)}")
            st.dataframe(df, use_container_width=True, hide_index=True)
        conn.close()

    except Exception as e:
        st.error(f"❌ Error: {e}")

# ── UPDATE PLAYER ──
elif operation == "✏️ Update Player":
    st.subheader("✏️ Update Player")

    player_id = st.number_input("Enter Player ID to Update", 
                                 min_value=1, step=1)

    if st.button("🔍 Find Player"):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM players WHERE player_id = %s
            """, (player_id,))
            player = cursor.fetchone()

            if player:
                st.session_state['player'] = player
                st.success(f"✅ Found: {player[1]}")
            else:
                st.warning("⚠️ Player not found!")
            conn.close()
        except Exception as e:
            st.error(f"❌ Error: {e}")

    if 'player' in st.session_state:
        player = st.session_state['player']
        col1, col2 = st.columns(2)

        with col1:
            new_name = st.text_input("Full Name", value=player[1])
            new_role = st.selectbox("Playing Role",
                                    ["Batsman", "Bowler",
                                     "All-rounder", "Wicket-keeper"],
                                    index=["Batsman", "Bowler",
                                           "All-rounder", 
                                           "Wicket-keeper"].index(
                                               player[3]) 
                                    if player[3] in ["Batsman", "Bowler",
                                                     "All-rounder",
                                                     "Wicket-keeper"] 
                                    else 0)
        with col2:
            new_batting = st.text_input("Batting Style", 
                                         value=player[4] or "")
            new_bowling = st.text_input("Bowling Style", 
                                         value=player[5] or "")

        if st.button("💾 Save Changes"):
            try:
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute("""
                    UPDATE players 
                    SET full_name=%s, playing_role=%s,
                        batting_style=%s, bowling_style=%s
                    WHERE player_id=%s
                """, (new_name, new_role, new_batting, 
                      new_bowling, player_id))
                conn.commit()
                st.success("✅ Player updated successfully!")
                del st.session_state['player']
                conn.close()
            except Exception as e:
                st.error(f"❌ Error: {e}")

# ── DELETE PLAYER ──
elif operation == "🗑️ Delete Player":
    st.subheader("🗑️ Delete Player")

    player_id = st.number_input("Enter Player ID to Delete", 
                                 min_value=1, step=1)

    if st.button("🔍 Find Player"):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT player_id, full_name, playing_role 
                FROM players WHERE player_id = %s
            """, (player_id,))
            player = cursor.fetchone()

            if player:
                st.session_state['del_player'] = player
                st.warning(f"⚠️ Found: {player[1]} ({player[2]})")
            else:
                st.warning("Player not found!")
            conn.close()
        except Exception as e:
            st.error(f"❌ Error: {e}")

    if 'del_player' in st.session_state:
        player = st.session_state['del_player']
        st.error(f"Are you sure you want to delete: **{player[1]}**?")

        if st.button("🗑️ Yes, Delete"):
            try:
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute("""
                    DELETE FROM players WHERE player_id = %s
                """, (player_id,))
                conn.commit()
                st.success("✅ Player deleted successfully!")
                del st.session_state['del_player']
                conn.close()
            except Exception as e:
                st.error(f"❌ Error: {e}")