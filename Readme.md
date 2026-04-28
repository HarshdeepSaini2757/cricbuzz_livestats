# 🏏 Cricbuzz LiveStats

A real-time cricket analytics dashboard built with Python, Streamlit, MySQL, and the Cricbuzz API.

## 🚀 Features
- 📺 **Live Matches** — Real-time scores and match status
- 📊 **Top Stats** — Player batting & bowling rankings
- 🔍 **SQL Analytics** — 25 advanced SQL queries
- 🛠️ **CRUD Operations** — Add, update, delete player records

## 🛠️ Tech Stack
- Python
- Streamlit
- MySQL
- Cricbuzz API (RapidAPI)
- Pandas

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/cricbuzz-livestats.git
cd cricbuzz-livestats
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Setup MySQL Database
- Create a database named `cricbuzz_db`
- Update credentials in `db_connection.py`

### 4. Run the app
```bash
streamlit run app.py
```

## 📁 Project Structure
cricbuzz_livestats/
├── app.py
├── db_connection.py
├── api_helper.py
├── data_fetcher.py
├── requirements.txt
└── pages/
├── 1_Live_Matches.py
├── 2_Top_Stats.py
├── 3_SQL_Queries.py
└── 4_CRUD_Operations.py

