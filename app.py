import streamlit as st

st.set_page_config(
    page_title="Cricbuzz LiveStats",
    page_icon="🏏",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .title {
        font-size: 3em;
        font-weight: bold;
        text-align: center;
        color: #f0a500;
        margin-bottom: 0;
    }
    .subtitle {
        font-size: 1.3em;
        text-align: center;
        color: #aaaaaa;
        margin-bottom: 30px;
    }
    .card {
        background: linear-gradient(135deg, #1e2130, #2a2d3e);
        border-radius: 15px;
        padding: 25px;
        text-align: center;
        border: 1px solid #3a3f5c;
        transition: transform 0.2s;
        height: 180px;
    }
    .card:hover {
        border-color: #f0a500;
    }
    .card-icon {
        font-size: 2.5em;
        margin-bottom: 10px;
    }
    .card-title {
        font-size: 1.2em;
        font-weight: bold;
        color: #f0a500;
        margin-bottom: 8px;
    }
    .card-desc {
        font-size: 0.9em;
        color: #aaaaaa;
    }
    .stats-box {
        background: linear-gradient(135deg, #1a1f2e, #252a3a);
        border-radius: 10px;
        padding: 20px;
        text-align: center;
        border: 1px solid #3a3f5c;
    }
    .stats-number {
        font-size: 2.5em;
        font-weight: bold;
        color: #f0a500;
    }
    .stats-label {
        font-size: 0.9em;
        color: #aaaaaa;
    }
    .footer {
        text-align: center;
        color: #555;
        font-size: 0.85em;
        margin-top: 40px;
    }
    .badge {
        display: inline-block;
        background-color: #f0a500;
        color: #000;
        border-radius: 20px;
        padding: 3px 12px;
        font-size: 0.8em;
        font-weight: bold;
        margin: 3px;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="title">🏏 Cricbuzz LiveStats</div>', 
            unsafe_allow_html=True)
st.markdown('<div class="subtitle">Real-Time Cricket Insights & SQL-Based Analytics</div>', 
            unsafe_allow_html=True)

st.markdown("---")

# Stats Row
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""
        <div class="stats-box">
            <div class="stats-number">11+</div>
            <div class="stats-label">Live Matches</div>
        </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
        <div class="stats-box">
            <div class="stats-number">25</div>
            <div class="stats-label">SQL Queries</div>
        </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
        <div class="stats-box">
            <div class="stats-number">8</div>
            <div class="stats-label">DB Tables</div>
        </div>
    """, unsafe_allow_html=True)
with col4:
    st.markdown("""
        <div class="stats-box">
            <div class="stats-number">4</div>
            <div class="stats-label">CRUD Ops</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Feature Cards
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""
        <div class="card">
            <div class="card-icon">📺</div>
            <div class="card-title">Live Matches</div>
            <div class="card-desc">Real-time scores, 
            match status and venue details 
            from Cricbuzz API</div>
        </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
        <div class="card">
            <div class="card-icon">📊</div>
            <div class="card-title">Top Stats</div>
            <div class="card-desc">Player batting & 
            bowling statistics across 
            all formats</div>
        </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
        <div class="card">
            <div class="card-icon">🔍</div>
            <div class="card-title">SQL Analytics</div>
            <div class="card-desc">25 advanced SQL queries 
            from beginner to 
            expert level</div>
        </div>
    """, unsafe_allow_html=True)
with col4:
    st.markdown("""
        <div class="card">
            <div class="card-icon">🛠️</div>
            <div class="card-title">CRUD Operations</div>
            <div class="card-desc">Add, view, update and 
            delete player records 
            in database</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# Tech Stack
st.markdown("### 🛠️ Tech Stack")
st.markdown("""
    <span class="badge">Python</span>
    <span class="badge">Streamlit</span>
    <span class="badge">MySQL</span>
    <span class="badge">REST API</span>
    <span class="badge">Pandas</span>
    <span class="badge">Cricbuzz API</span>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# How to use
st.markdown("### 📖 How to Use")
col1, col2 = st.columns(2)
with col1:
    st.info("""
    **Navigate using the sidebar on the left:**
    - 🏠 **app** → Home page
    - 📺 **Live Matches** → Live scores
    - 📊 **Top Stats** → Player rankings
    """)
with col2:
    st.info("""
    **More pages in sidebar:**
    - 🔍 **SQL Queries** → Run 25 queries
    - 🛠️ **CRUD Operations** → Manage data
    - ✍️ Custom SQL query editor
    """)

# Footer
st.markdown("""
    <div class="footer">
        Built with ❤️ using Python, Streamlit & MySQL | 
        Data from Cricbuzz API
    </div>
""", unsafe_allow_html=True)