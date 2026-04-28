import streamlit as st
import pandas as pd
import sys
sys.path.append('utils')
from db_connection import get_connection

st.set_page_config(page_title="SQL Analytics", page_icon="🔍", layout="wide")
st.title("🔍 SQL Queries & Analytics")
st.markdown("---")

queries = {
    "1. All Players from a Team": """
        SELECT p.full_name, p.playing_role, 
               p.batting_style, p.bowling_style,
               t.team_name
        FROM players p
        JOIN teams t ON p.team_id = t.team_id
        ORDER BY t.team_name
    """,

    "2. Matches in Last 30 Days": """
        SELECT m.match_description, t1.team_name as Team1,
               t2.team_name as Team2, v.venue_name, 
               v.city, m.match_date
        FROM matches m
        JOIN teams t1 ON m.team1_id = t1.team_id
        JOIN teams t2 ON m.team2_id = t2.team_id
        JOIN venues v ON m.venue_id = v.venue_id
        WHERE m.match_date >= DATE_SUB(CURDATE(), INTERVAL 30 DAY)
        ORDER BY m.match_date DESC
    """,

    "3. Top 10 Highest Run Scorers": """
        SELECT p.full_name, t.team_name,
               SUM(b.runs_scored) as total_runs,
               ROUND(AVG(b.runs_scored), 2) as batting_average,
               COUNT(CASE WHEN b.runs_scored >= 100 
                     THEN 1 END) as centuries
        FROM batting_stats b
        JOIN players p ON b.player_id = p.player_id
        JOIN teams t ON p.team_id = t.team_id
        GROUP BY p.player_id, p.full_name, t.team_name
        ORDER BY total_runs DESC
        LIMIT 10
    """,

    "4. Venues With Capacity Over 50000": """
        SELECT venue_name, city, country, capacity
        FROM venues
        WHERE capacity > 50000
        ORDER BY capacity DESC
    """,

    "5. Matches Won Per Team": """
        SELECT t.team_name, COUNT(*) as total_wins
        FROM matches m
        JOIN teams t ON m.winner_id = t.team_id
        WHERE m.winner_id IS NOT NULL
        GROUP BY t.team_name
        ORDER BY total_wins DESC
    """,

    "6. Players Count By Role": """
        SELECT playing_role, COUNT(*) as total_players
        FROM players
        GROUP BY playing_role
        ORDER BY total_players DESC
    """,

    "7. Highest Score Per Format": """
        SELECT b.match_format, 
               MAX(b.runs_scored) as highest_score,
               p.full_name as player_name
        FROM batting_stats b
        JOIN players p ON b.player_id = p.player_id
        GROUP BY b.match_format, p.full_name
        ORDER BY highest_score DESC
    """,

    "8. Series Started in 2024": """
        SELECT series_name, host_country, match_type,
               start_date, total_matches
        FROM series
        WHERE YEAR(start_date) = 2024
        ORDER BY start_date
    """,

    "9. All-Rounders With 1000+ Runs & 50+ Wickets": """
        SELECT p.full_name, t.team_name,
               SUM(b.runs_scored) as total_runs,
               SUM(bw.wickets) as total_wickets,
               b.match_format
        FROM players p
        JOIN teams t ON p.team_id = t.team_id
        LEFT JOIN batting_stats b ON p.player_id = b.player_id
        LEFT JOIN bowling_stats bw ON p.player_id = bw.player_id
        WHERE p.playing_role = 'All-rounder'
        GROUP BY p.player_id, p.full_name, t.team_name, b.match_format
        HAVING total_runs > 1000 AND total_wickets > 50
    """,

    "10. Last 20 Completed Matches": """
        SELECT m.match_description,
               t1.team_name as Team1,
               t2.team_name as Team2,
               tw.team_name as Winner,
               m.victory_margin,
               m.victory_type,
               v.venue_name
        FROM matches m
        JOIN teams t1 ON m.team1_id = t1.team_id
        JOIN teams t2 ON m.team2_id = t2.team_id
        LEFT JOIN teams tw ON m.winner_id = tw.team_id
        JOIN venues v ON m.venue_id = v.venue_id
        WHERE m.status = 'Complete'
        ORDER BY m.match_date DESC
        LIMIT 20
    """,

    "11. Player Performance Across Formats": """
        SELECT p.full_name,
               SUM(CASE WHEN b.match_format = 'TEST' 
                   THEN b.runs_scored ELSE 0 END) as test_runs,
               SUM(CASE WHEN b.match_format = 'ODI' 
                   THEN b.runs_scored ELSE 0 END) as odi_runs,
               SUM(CASE WHEN b.match_format = 'T20' 
                   THEN b.runs_scored ELSE 0 END) as t20_runs,
               ROUND(AVG(b.runs_scored), 2) as overall_average
        FROM batting_stats b
        JOIN players p ON b.player_id = p.player_id
        GROUP BY p.player_id, p.full_name
        HAVING COUNT(DISTINCT b.match_format) >= 1
        ORDER BY overall_average DESC
    """,

    "12. Home vs Away Performance": """
        SELECT t.team_name,
               SUM(CASE WHEN v.country = t.country 
                   AND m.winner_id = t.team_id 
                   THEN 1 ELSE 0 END) as home_wins,
               SUM(CASE WHEN v.country != t.country 
                   AND m.winner_id = t.team_id 
                   THEN 1 ELSE 0 END) as away_wins
        FROM teams t
        JOIN matches m ON (m.team1_id = t.team_id 
                      OR m.team2_id = t.team_id)
        JOIN venues v ON m.venue_id = v.venue_id
        GROUP BY t.team_id, t.team_name
        ORDER BY home_wins DESC
    """,

    "13. Batting Partnerships 100+ Runs": """
        SELECT 
            p1.full_name as Batsman1,
            p2.full_name as Batsman2,
            (b1.runs_scored + b2.runs_scored) as partnership_runs,
            b1.innings
        FROM batting_stats b1
        JOIN batting_stats b2 
            ON b1.match_id = b2.match_id
            AND b1.innings = b2.innings
            AND b1.batting_position + 1 = b2.batting_position
        JOIN players p1 ON b1.player_id = p1.player_id
        JOIN players p2 ON b2.player_id = p2.player_id
        WHERE (b1.runs_scored + b2.runs_scored) >= 100
        ORDER BY partnership_runs DESC
    """,

    "14. Bowler Performance By Venue": """
        SELECT p.full_name, v.venue_name,
               ROUND(AVG(bw.economy_rate), 2) as avg_economy,
               SUM(bw.wickets) as total_wickets,
               COUNT(bw.match_id) as matches_played
        FROM bowling_stats bw
        JOIN players p ON bw.player_id = p.player_id
        JOIN matches m ON bw.match_id = m.match_id
        JOIN venues v ON m.venue_id = v.venue_id
        WHERE bw.overs_bowled >= 4
        GROUP BY p.player_id, p.full_name, v.venue_id, v.venue_name
        HAVING matches_played >= 3
        ORDER BY avg_economy ASC
    """,

    "15. Players In Close Matches": """
        SELECT p.full_name,
               ROUND(AVG(b.runs_scored), 2) as avg_runs,
               COUNT(DISTINCT b.match_id) as close_matches
        FROM batting_stats b
        JOIN players p ON b.player_id = p.player_id
        JOIN matches m ON b.match_id = m.match_id
        WHERE (m.victory_type = 'runs' 
               AND CAST(m.victory_margin AS UNSIGNED) < 50)
           OR (m.victory_type = 'wickets' 
               AND CAST(m.victory_margin AS UNSIGNED) < 5)
        GROUP BY p.player_id, p.full_name
        ORDER BY avg_runs DESC
    """,

    "16. Player Batting Trend By Year": """
        SELECT p.full_name,
               YEAR(b.match_date) as year,
               ROUND(AVG(b.runs_scored), 2) as avg_runs,
               ROUND(AVG(b.strike_rate), 2) as avg_strike_rate,
               COUNT(b.match_id) as matches_played
        FROM batting_stats b
        JOIN players p ON b.player_id = p.player_id
        WHERE b.match_date >= '2020-01-01'
        GROUP BY p.player_id, p.full_name, YEAR(b.match_date)
        HAVING matches_played >= 5
        ORDER BY p.full_name, year
    """,

    "17. Toss Win Advantage Analysis": """
        SELECT m.toss_decision,
               COUNT(*) as total_matches,
               SUM(CASE WHEN m.toss_winner_id = m.winner_id 
                   THEN 1 ELSE 0 END) as toss_winner_won,
               ROUND(SUM(CASE WHEN m.toss_winner_id = m.winner_id 
                   THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) 
                   as win_percentage
        FROM matches m
        WHERE m.toss_winner_id IS NOT NULL 
          AND m.winner_id IS NOT NULL
        GROUP BY m.toss_decision
    """,

    "18. Most Economical Bowlers": """
        SELECT p.full_name, t.team_name,
               ROUND(AVG(bw.economy_rate), 2) as economy_rate,
               SUM(bw.wickets) as total_wickets,
               COUNT(bw.match_id) as matches
        FROM bowling_stats bw
        JOIN players p ON bw.player_id = p.player_id
        JOIN teams t ON p.team_id = t.team_id
        WHERE bw.match_format IN ('ODI', 'T20')
        GROUP BY p.player_id, p.full_name, t.team_name
        HAVING matches >= 10
           AND AVG(bw.overs_bowled) >= 2
        ORDER BY economy_rate ASC
        LIMIT 10
    """,

    "19. Most Consistent Batsmen": """
        SELECT p.full_name, t.team_name,
               ROUND(AVG(b.runs_scored), 2) as avg_runs,
               ROUND(STD(b.runs_scored), 2) as std_deviation,
               COUNT(b.stat_id) as innings
        FROM batting_stats b
        JOIN players p ON b.player_id = p.player_id
        JOIN teams t ON p.team_id = t.team_id
        WHERE b.balls_faced >= 10
          AND b.match_date >= '2022-01-01'
        GROUP BY p.player_id, p.full_name, t.team_name
        HAVING innings >= 10
        ORDER BY std_deviation ASC
    """,

    "20. Player Format Analysis": """
        SELECT p.full_name,
               COUNT(CASE WHEN b.match_format = 'TEST' 
                     THEN 1 END) as test_matches,
               COUNT(CASE WHEN b.match_format = 'ODI' 
                     THEN 1 END) as odi_matches,
               COUNT(CASE WHEN b.match_format = 'T20' 
                     THEN 1 END) as t20_matches,
               ROUND(AVG(CASE WHEN b.match_format = 'TEST' 
                     THEN b.runs_scored END), 2) as test_avg,
               ROUND(AVG(CASE WHEN b.match_format = 'ODI' 
                     THEN b.runs_scored END), 2) as odi_avg,
               ROUND(AVG(CASE WHEN b.match_format = 'T20' 
                     THEN b.runs_scored END), 2) as t20_avg
        FROM batting_stats b
        JOIN players p ON b.player_id = p.player_id
        GROUP BY p.player_id, p.full_name
        HAVING (test_matches + odi_matches + t20_matches) >= 20
        ORDER BY (test_matches + odi_matches + t20_matches) DESC
    """,

    "21. Comprehensive Player Rankings": """
        SELECT p.full_name, t.team_name,
               b.match_format,
               ROUND(
                   (COALESCE(SUM(b.runs_scored),0) * 0.01) +
                   (COALESCE(AVG(b.runs_scored),0) * 0.5) +
                   (COALESCE(AVG(b.strike_rate),0) * 0.3) +
                   (COALESCE(SUM(bw.wickets),0) * 2) +
                   (COALESCE(SUM(f.catches),0) * 3) +
                   (COALESCE(SUM(f.stumpings),0) * 5)
               , 2) as performance_score
        FROM players p
        JOIN teams t ON p.team_id = t.team_id
        LEFT JOIN batting_stats b ON p.player_id = b.player_id
        LEFT JOIN bowling_stats bw ON p.player_id = bw.player_id
            AND bw.match_id = b.match_id
        LEFT JOIN fielding_stats f ON p.player_id = f.player_id
            AND f.match_id = b.match_id
        GROUP BY p.player_id, p.full_name, t.team_name, b.match_format
        ORDER BY performance_score DESC
        LIMIT 20
    """,

    "22. Head to Head Team Analysis": """
        SELECT t1.team_name as Team1,
               t2.team_name as Team2,
               COUNT(*) as total_matches,
               SUM(CASE WHEN m.winner_id = t1.team_id 
                   THEN 1 ELSE 0 END) as team1_wins,
               SUM(CASE WHEN m.winner_id = t2.team_id 
                   THEN 1 ELSE 0 END) as team2_wins,
               ROUND(SUM(CASE WHEN m.winner_id = t1.team_id 
                   THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) 
                   as team1_win_pct
        FROM matches m
        JOIN teams t1 ON m.team1_id = t1.team_id
        JOIN teams t2 ON m.team2_id = t2.team_id
        WHERE m.match_date >= DATE_SUB(CURDATE(), INTERVAL 3 YEAR)
        GROUP BY t1.team_id, t2.team_id, 
                 t1.team_name, t2.team_name
        HAVING total_matches >= 2
        ORDER BY total_matches DESC
    """,

    "23. Recent Player Form Analysis": """
        SELECT p.full_name,
               ROUND(AVG(CASE WHEN rn <= 5 
                   THEN b.runs_scored END), 2) as last_5_avg,
               ROUND(AVG(b.runs_scored), 2) as last_10_avg,
               ROUND(AVG(b.strike_rate), 2) as avg_strike_rate,
               COUNT(CASE WHEN b.runs_scored >= 50 
                     THEN 1 END) as fifties,
               CASE
                   WHEN AVG(b.runs_scored) >= 50 THEN 'Excellent Form'
                   WHEN AVG(b.runs_scored) >= 35 THEN 'Good Form'
                   WHEN AVG(b.runs_scored) >= 20 THEN 'Average Form'
                   ELSE 'Poor Form'
               END as form_category
        FROM (
            SELECT b.*, 
                   ROW_NUMBER() OVER (
                       PARTITION BY b.player_id 
                       ORDER BY b.match_date DESC
                   ) as rn
            FROM batting_stats b
        ) b
        JOIN players p ON b.player_id = p.player_id
        WHERE b.rn <= 10
        GROUP BY p.player_id, p.full_name
        ORDER BY last_10_avg DESC
    """,

    "24. Best Batting Partnerships": """
        SELECT p1.full_name as Batsman1,
               p2.full_name as Batsman2,
               COUNT(*) as total_partnerships,
               ROUND(AVG(b1.runs_scored + b2.runs_scored), 2) 
                   as avg_partnership,
               SUM(CASE WHEN (b1.runs_scored + b2.runs_scored) >= 50 
                   THEN 1 ELSE 0 END) as partnerships_over_50,
               MAX(b1.runs_scored + b2.runs_scored) as highest_partnership
        FROM batting_stats b1
        JOIN batting_stats b2 
            ON b1.match_id = b2.match_id
            AND b1.innings = b2.innings
            AND b1.batting_position + 1 = b2.batting_position
        JOIN players p1 ON b1.player_id = p1.player_id
        JOIN players p2 ON b2.player_id = p2.player_id
        GROUP BY p1.player_id, p2.player_id, 
                 p1.full_name, p2.full_name
        HAVING total_partnerships >= 5
        ORDER BY avg_partnership DESC
    """,

    "25. Player Career Trajectory": """
        SELECT p.full_name,
               CONCAT(YEAR(b.match_date), '-Q', 
                      QUARTER(b.match_date)) as quarter,
               ROUND(AVG(b.runs_scored), 2) as avg_runs,
               ROUND(AVG(b.strike_rate), 2) as avg_strike_rate,
               COUNT(*) as matches,
               CASE
                   WHEN AVG(b.runs_scored) > LAG(AVG(b.runs_scored)) 
                        OVER (PARTITION BY p.player_id 
                              ORDER BY YEAR(b.match_date), 
                              QUARTER(b.match_date))
                   THEN 'Improving'
                   WHEN AVG(b.runs_scored) < LAG(AVG(b.runs_scored)) 
                        OVER (PARTITION BY p.player_id 
                              ORDER BY YEAR(b.match_date), 
                              QUARTER(b.match_date))
                   THEN 'Declining'
                   ELSE 'Stable'
               END as trend
        FROM batting_stats b
        JOIN players p ON b.player_id = p.player_id
        GROUP BY p.player_id, p.full_name, 
                 YEAR(b.match_date), QUARTER(b.match_date)
        HAVING matches >= 3
        ORDER BY p.full_name, quarter
    """,
}

# Sidebar query selector
st.sidebar.title("📋 Select Query")
selected_query = st.sidebar.selectbox(
    "Choose a query", list(queries.keys())
)

# Display selected query
st.subheader(f"Query: {selected_query}")
sql = queries[selected_query].strip()
st.code(sql, language="sql")

if st.button("▶️ Run Query"):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(sql)
        rows = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]
        df = pd.DataFrame(rows, columns=columns)

        if df.empty:
            st.warning("⚠️ No data found for this query yet.")
        else:
            st.success(f"✅ {len(df)} rows returned")
            st.dataframe(df, use_container_width=True, hide_index=True)
        conn.close()

    except Exception as e:
        st.error(f"❌ Query error: {e}")

# Custom query section
st.markdown("---")
st.subheader("✍️ Write Your Own Query")
custom_sql = st.text_area("Enter SQL query here:",
                          "SELECT * FROM teams LIMIT 5;")
if st.button("▶️ Run Custom Query"):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(custom_sql)
        rows = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]
        df = pd.DataFrame(rows, columns=columns)
        st.success(f"✅ {len(df)} rows returned")
        st.dataframe(df, use_container_width=True, hide_index=True)
        conn.close()
    except Exception as e:
        st.error(f"❌ Query error: {e}")