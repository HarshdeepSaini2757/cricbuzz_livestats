import requests
from datetime import datetime
from db_connection import get_connection

API_KEY = "108e1a01edmsh3ff911d353c8307p112513jsn9cfa443880ef"
BASE_URL = "https://cricbuzz-cricket.p.rapidapi.com"

HEADERS = {
    "x-rapidapi-key": API_KEY,
    "x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
}

def insert_team(cursor, team_id, team_name, country):
    cursor.execute("""
        INSERT IGNORE INTO teams (team_id, team_name, country, team_type)
        VALUES (%s, %s, %s, %s)
    """, (team_id, team_name, country, 'International'))

def insert_venue(cursor, venue_info):
    cursor.execute("""
        INSERT IGNORE INTO venues (venue_id, venue_name, city, country, capacity)
        VALUES (%s, %s, %s, %s, %s)
    """, (venue_info['id'], venue_info['ground'], venue_info['city'], 'Unknown', 0))

def insert_match(cursor, match_info):
    start_date = datetime.fromtimestamp(
        int(match_info['startDate']) / 1000
    ).strftime('%Y-%m-%d')

    cursor.execute("""
        INSERT IGNORE INTO matches 
        (match_id, match_description, team1_id, team2_id, venue_id, 
         match_date, match_format, status)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        match_info['matchId'],
        match_info.get('matchDesc', ''),
        match_info['team1']['teamId'],
        match_info['team2']['teamId'],
        match_info['venueInfo']['id'],
        start_date,
        match_info.get('matchFormat', ''),
        match_info.get('state', '')
    ))

def fetch_and_store_matches():
    conn = get_connection()
    if not conn:
        print("❌ Database connection failed!")
        return

    cursor = conn.cursor()

    try:
        # Fetch live matches
        url = f"{BASE_URL}/matches/v1/live"
        response = requests.get(url, headers=HEADERS)
        data = response.json()

        match_count = 0

        for type_match in data.get('typeMatches', []):
            for series_match in type_match.get('seriesMatches', []):
                series_data = series_match.get('seriesAdWrapper', {})
                matches = series_data.get('matches', [])

                for match in matches:
                    match_info = match.get('matchInfo', {})

                    # Insert teams
                    team1 = match_info['team1']
                    team2 = match_info['team2']
                    insert_team(cursor, team1['teamId'], 
                               team1['teamName'], 'Unknown')
                    insert_team(cursor, team2['teamId'], 
                               team2['teamName'], 'Unknown')

                    # Insert venue
                    insert_venue(cursor, match_info['venueInfo'])

                    # Insert match
                    insert_match(cursor, match_info)
                    match_count += 1

        conn.commit()
        print(f"✅ Successfully inserted {match_count} matches!")

    except Exception as e:
        print(f"❌ Error: {e}")
        conn.rollback()
    finally:
        cursor.close()
        conn.close()

if __name__ == "__main__":
    fetch_and_store_matches()