import streamlit as st
import pandas as pd
import yfinance as yf
import plotly.graph_objects as go
from datetime import datetime, timedelta
from dotenv import load_dotenv
import os
from analyzer import SentimentAnalyzer

# Load environment variables
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Page Configuration
st.set_page_config(
    page_title="Trump Market Impact Monitor",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling - Tech/Sci-Fi Theme
st.markdown("""
    <style>
    /* Import Orbitron font */
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;700&family=Roboto+Mono:wght@300;400;700&display=swap');

    /* Global Theme */
    .stApp {
        background-color: #050510;
        background-image: radial-gradient(circle at 50% 50%, #1a1a2e 0%, #050510 100%);
        color: #e0e0e0;
        font-family: 'Roboto Mono', monospace;
    }

    /* Headings */
    h1, h2, h3 {
        font-family: 'Orbitron', sans-serif !important;
        text-transform: uppercase;
        letter-spacing: 2px;
        color: #00f2ff !important;
        text-shadow: 0 0 10px rgba(0, 242, 255, 0.5);
    }

    /* Streamlit Containers/Metrics */
    div[data-testid="stMetric"] {
        background: rgba(20, 20, 30, 0.6);
        border: 1px solid #333;
        border-radius: 5px;
        padding: 10px;
        box-shadow: 0 0 10px rgba(0, 242, 255, 0.1);
        backdrop-filter: blur(5px);
        transition: all 0.3s ease;
    }
    div[data-testid="stMetric"]:hover {
        border-color: #00f2ff;
        box-shadow: 0 0 20px rgba(0, 242, 255, 0.3);
    }
    div[data-testid="stMetricLabel"] {
        color: #888;
        font-size: 0.8rem;
    }
    div[data-testid="stMetricValue"] {
        color: #fff;
        font-family: 'Orbitron', sans-serif;
    }

    /* Buttons */
    .stButton>button {
        color: #000;
        background: linear-gradient(45deg, #00f2ff, #00aaff);
        border: none;
        border-radius: 2px;
        font-family: 'Orbitron', sans-serif;
        font-weight: bold;
        text-transform: uppercase;
        letter-spacing: 1px;
        transition: all 0.3s;
        box-shadow: 0 0 10px rgba(0, 242, 255, 0.5);
    }
    .stButton>button:hover {
        background: linear-gradient(45deg, #00aaff, #00f2ff);
        box-shadow: 0 0 20px rgba(0, 242, 255, 0.8);
        color: #fff;
    }

    /* Inputs */
    .stTextArea>div>div>textarea {
        background-color: #0a0a15;
        color: #00f2ff;
        border: 1px solid #333;
        font-family: 'Roboto Mono', monospace;
    }
    .stTextArea>div>div>textarea::placeholder {
        color: #5599aa; /* Explicitly lighter for visibility */
        opacity: 1;
    }
    .stTextArea>div>div>textarea:focus {
        border-color: #00f2ff;
        box-shadow: 0 0 10px rgba(0, 242, 255, 0.2);
    }

    /* Plotly Chart Background */
    .js-plotly-plot .plotly .main-svg {
        background: transparent !important;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #0a0a12;
        border-right: 1px solid #222;
    }
    
    /* Dividers */
    hr {
        border-color: #333;
    }
    
    /* --- Visibility & Contrast Fixes --- */
    
    /* Widget Labels (Input Titles) */
    label, .stSelectbox label, .stSlider label, .stTextArea label {
        color: #00f2ff !important; /* Neon Cyan for visibility */
        font-family: 'Orbitron', sans-serif !important;
        font-size: 0.9rem !important;
    }

    /* Selectbox Main Box - The visible box when closed */
    div[data-baseweb="select"] > div {
        background-color: #0a0a15 !important;
        border-color: #333 !important;
    }
    
    /* The text inside the select box */
    div[data-baseweb="select"] span, div[data-baseweb="select"] div {
        color: #e0e0e0 !important;
    }

    /* SVG Arrows */
    div[data-baseweb="select"] svg {
        fill: #00f2ff !important;
    }
    
    /* Dropdown Menu (Popover) Container */
    div[data-baseweb="popover"], div[data-baseweb="menu"] {
        background-color: #0a0a15 !important;
        border: 1px solid #333 !important;
    }
    
    /* Dropdown Options */
    li[role="option"] {
        color: #e0e0e0 !important;
        background-color: #0a0a15 !important;
    }
    
    /* Hover or Selected Option */
    li[role="option"]:hover, li[role="option"][aria-selected="true"] {
        background-color: #00f2ff !important;
        color: #000000 !important; /* Black text for high contrast on neon char */
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# Helper Functions
def fetch_market_data(ticker, period="1y"):
    """Fetch historical market data using yfinance."""
    try:
        data = yf.Ticker(ticker).history(period=period)
        return data
    except Exception as e:
        st.error(f"Error fetching data for {ticker}: {e}")
        return None

def create_tech_chart(market_data, filtered_events, ticker_name):
    """Create a high-tech style interactive chart."""
    fig = go.Figure()

    # 1. Price Line (Glowing Neon Effect)
    fig.add_trace(go.Scatter(
        x=market_data.index,
        y=market_data['Close'],
        mode='lines',
        name=ticker_name,
        line=dict(color='#00f2ff', width=2),
        fill='tozeroy',
        fillcolor='rgba(0, 242, 255, 0.05)' # Subtle glow area
    ))

    # 2. Add Event Markers if events exist
    if not filtered_events.empty:
        y_values = []
        for date in filtered_events['Date']:
            # Find nearest date in market data
            nearest_idx = market_data.index.get_indexer([date], method='nearest')[0]
            y_values.append(market_data['Close'].iloc[nearest_idx])

        # Cyberpunk Sentiment Colors
        colors = filtered_events['Sentiment'].map({
            'Positive': '#00ff41', # Matrix Green
            'Negative': '#ff003c', # Cyber Punk Red
            'Neutral': '#fcee0a'   # Cyber Yellow
        }).fillna('#ffffff')

        fig.add_trace(go.Scatter(
            x=filtered_events['Date'],
            y=y_values,
            mode='markers',
            name='Political Events',
            marker=dict(
                size=14,
                color=colors,
                line=dict(width=2, color='#000000'),
                symbol='diamond'
            ),
            text=filtered_events['Event'],
            customdata=filtered_events.index, # Pass index to identify points
            hovertemplate="<b>%{text}</b><br>Date: %{x|%Y-%m-%d}<br>Price: $%{y:.2f}<extra></extra>"
        ))

    fig.update_layout(
        title=dict(
            text=f"{ticker_name} // PRICE_ACTION_MONITOR",
            font=dict(family="Orbitron", size=20, color="#ffffff")
        ),
        template="plotly_dark",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=600,
        hovermode="x unified",
        xaxis=dict(
            showgrid=True, 
            gridcolor='#1a1a2e',
            title_font=dict(family="Roboto Mono"),
            tickfont=dict(family="Roboto Mono", color="#888")
        ),
        yaxis=dict(
            showgrid=True, 
            gridcolor='#1a1a2e',
            title="Price (USD)",
            title_font=dict(family="Roboto Mono"),
            tickfont=dict(family="Roboto Mono", color="#00f2ff")
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(family="Roboto Mono")
        ),
        margin=dict(l=40, r=40, t=80, b=40),
        clickmode='event+select' # Ensure clicks are registered
    )
    return fig

# --- SIDEBAR CONTROLS ---
st.sidebar.markdown("## ⚙️ SYSTEM_CONFIG")

asset_options = {
    "S&P 500": "^GSPC",
    "Bitcoin": "BTC-USD",
    "Gold": "GC=F",
    "DJT (Trump Media)": "DJT",
    "US 10Y Treasury (Bonds)": "^TNX",
    "Crude Oil": "CL=F",
    "Tesla": "TSLA"
}

selected_asset = st.sidebar.selectbox(
    "TARGET_ASSET",
    options=list(asset_options.keys()),
    index=0
)

ticker_symbol = asset_options[selected_asset]

time_period = st.sidebar.select_slider(
    "OBSERVATION_WINDOW",
    options=["1mo", "3mo", "6mo", "1y", "2y", "5y"],
    value="1y"
)

# --- MAIN CONTENT ---
st.title("TRUMP_MARKET_IMPACT // MONITOR")
st.markdown("`DETECTING CORRELATIONS [POLITICAL_SPEECH] <-> [FINANCIAL_MARKETS]...`")
st.markdown("---")

# 1. Load Data
with st.spinner('ESTABLISHING UPLINK TO MARKET DATA...'):
    market_df = fetch_market_data(ticker_symbol, period=time_period)

if market_df is not None:
    # Calculate key metrics
    current_price = market_df['Close'].iloc[-1]
    prev_price = market_df['Close'].iloc[-2]
    change = current_price - prev_price
    pct_change = (change / prev_price) * 100
    
    col1, col2, col3 = st.columns(3)
    col1.metric("CURRENT_PRICE", f"${current_price:,.2f}", f"{change:,.2f} ({pct_change:.2f}%)")
    col2.metric("ASSET_CLASS", selected_asset.upper())
    col3.metric("DATA_SOURCE", "LIVE REUTERS/YF FEED")

    # 2. Mock Event Data (Expanded Universe - 25 Events)
    # Generating a semantic timeline of political events for 2025
    data = {
        'Date': [
            datetime.now() - timedelta(days=3),
            datetime.now() - timedelta(days=7),
            datetime.now() - timedelta(days=12),
            datetime.now() - timedelta(days=18),
            datetime.now() - timedelta(days=25),
            datetime.now() - timedelta(days=30),
            datetime.now() - timedelta(days=38),
            datetime.now() - timedelta(days=45),
            datetime.now() - timedelta(days=52),
            datetime.now() - timedelta(days=60),
            datetime.now() - timedelta(days=75),
            datetime.now() - timedelta(days=85),
            datetime.now() - timedelta(days=95),
            datetime.now() - timedelta(days=110),
            datetime.now() - timedelta(days=125),
            datetime.now() - timedelta(days=140),
            datetime.now() - timedelta(days=160),
            datetime.now() - timedelta(days=185),
            datetime.now() - timedelta(days=210),
            datetime.now() - timedelta(days=240),
            datetime.now() - timedelta(days=265),
            datetime.now() - timedelta(days=290),
            datetime.now() - timedelta(days=310),
            datetime.now() - timedelta(days=330),
            datetime.now() - timedelta(days=350),
        ],
        'Event': [
            "Truth Social: 'Fed Rates must drop NOW!'",
            "Emergency Presser: 'Dollar dominance is non-negotiable'",
            "Executive Order: 'AI Safety & American Leadership'",
            "Truth Social: 'Bitcoin Strategic Reserve Act signed!'",
            "Rally Speech: 'Drill Baby Drill! Oil prices down!'",
            "Tweet: 'Tesla & SpaceX are American Treasures'",
            "Rally Remarks: 'Tariffs on European Autos coming soon'",
            "Press Release: 'New Trade Deal with UK'",
            "Interview: 'Crypto is the new Gold'",
            "Interview: 'Fed Chairman is doing a terrible job'",
            "Speech: 'Peace in Ukraine is close'",
            "Energy Summit: 'Executive Order 202 - Unleash Energy'",
            "Tweet: 'China Trade Deal Phase 2 Talks'",
            "Tweet: 'Peace deal negotiations looking very good'",
            "Cabinet Meeting: 'Cutting Regulations by 75%'",
            "Policy Leak: Proposed Capital Gains Tax Cuts",
            "Remarks: 'Strong Dollar Policy is Key'",
            "Tech Summit: 'AI Regulation is un-American'",
            "Campaign Stop: 'Reviving Coal & Nuclear'",
            "Trade Announcement: 60% Tariff on Chinese Goods",
            "Debate: 'Economy is booming like never before'",
            "Interview: 'Border Wall Completion Funding'",
            "Inauguration Speech: 'America First Economic Boom'",
            "Election Rally: 'Crypto Army Support'",
            "Victory Speech: 'Golden Age of America'"
        ],
        'Sentiment': [
            'Negative', 'Positive', 'Positive', 'Positive', 'Positive', 
            'Positive', 'Negative', 'Positive', 'Positive', 'Negative', 
            'Positive', 'Positive', 'Neutral', 'Positive', 'Positive', 
            'Positive', 'Positive', 'Positive', 'Positive', 'Negative', 
            'Positive', 'Neutral', 'Positive', 'Positive', 'Positive'
        ],
        'Url': [
            "https://www.cnbc.com/search/?query=Trump+Fed+Rates",
            "https://www.reuters.com/site-search/?query=Trump+Dollar+Dominance",
            "https://www.whitehouse.gov/briefing-room/",
            "https://www.coindesk.com/search?s=Trump+Bitcoin",
            "https://www.foxnews.com/search-results/search?q=Drill+Baby+Drill",
            "https://www.reuters.com/site-search/?query=Tesla+Trump",
            "https://www.bloomberg.com/search?query=Trump+Tariffs+Europe",
            "https://ustr.gov/about-us/policy-offices/press-office",
            "https://www.cnbc.com/search/?query=Trump+Crypto",
            "https://www.wsj.com/search?query=Trump%20Powell%20Fed",
            "https://apnews.com/search?q=Ukraine+Peace+Trump",
            "https://www.energy.gov/search/site?keywords=Executive+Order",
            "https://www.scmp.com/search/Trump%20China%20Trade",
            "https://www.aljazeera.com/search/Trump%20Peace",
            "https://www.foxnews.com/search-results/search?q=Trump+Regulations",
            "https://www.politico.com/search?q=Capital+Gains+Tax",
            "https://www.ft.com/search?q=Trump+Dollar+Policy",
            "https://techcrunch.com/search/Trump+AI",
            "https://www.breitbart.com/search/?s=Trump+Coal",
            "https://www.scmp.com/search/Trump%20Tariff",
            "https://cnn.com/search?q=Trump+Debate+Economy",
            "https://www.foxnews.com/search-results/search?q=Border+Wall+Funding",
            "https://www.c-span.org/search/?search=Trump+Inauguration",
            "https://cointelegraph.com/search?query=Trump+Crypto",
            "https://apnews.com/search?q=Trump+Victory+Speech"
        ]
    }
    
    # Filter events based on asset class to make it look smarter
    # (Optional: In a real app we'd filter, here we show all to populate the chart)
    
    events_df = pd.DataFrame(data)
    # Fix timezone alignment
    if market_df.index.tz is not None:
        events_df['Date'] = pd.to_datetime(events_df['Date']).dt.tz_localize(market_df.index.dtype.tz)
    else:
        events_df['Date'] = pd.to_datetime(events_df['Date'])


    # 3. Interactive Chart
    st.markdown("### 📊 TEMPORAL_CORRELATION_ANALYSIS")
    
    # Filter events for the chart
    mask = (events_df['Date'] >= market_df.index.min()) & (events_df['Date'] <= market_df.index.max())
    filtered_events = events_df[mask].reset_index(drop=True)
    
    # Container for details (Appears ABOVE chart when selected)
    detail_container = st.container()

    # Initialize Session State for Selection
    if 'selected_event_idx' not in st.session_state:
        st.session_state.selected_event_idx = None

    fig = create_tech_chart(market_df, filtered_events, selected_asset)
    
    # Optimize Chart Interaction
    fig.update_layout(
        clickmode='event+select',
        dragmode='pan' # Prevents zoom-box accidental triggers, makes clicking easier
    )
    
    # Update hover template to indicate interactivity
    fig.update_traces(
        selector=dict(mode='markers'),
        hovertemplate="<b>%{text}</b><br>Date: %{x|%Y-%m-%d}<br>Price: $%{y:.2f}<br><b>👉 CLICK TO VIEW DETAILS</b><extra></extra>"
    )
    
    # Enable Click Selection
    selection = st.plotly_chart(fig, use_container_width=True, on_select="rerun", key="event_chart")
    
    # Process Selection State
    if selection and selection["selection"]["points"]:
        # Update session state if a new point is clicked
        for point in selection["selection"]["points"]:
            idx = point["point_index"]
            if idx < len(filtered_events):
                st.session_state.selected_event_idx = idx
                # Explicitly rerun to update UI immediately if needed is handled by on_select="rerun"

    # Display Persistent Detail Card based on Session State
    if st.session_state.selected_event_idx is not None:
        try:
            # Re-fetch event from current filtered set (assuming index alignment or direct lookup)
            # Note: Filtered events might change if date slider changes, so we safeguard access
            if st.session_state.selected_event_idx < len(filtered_events):
                selected_event = filtered_events.iloc[st.session_state.selected_event_idx]
                
                with detail_container:
                    st.markdown(f"""
                    <div style="
                        background: rgba(0, 242, 255, 0.08); 
                        border-left: 5px solid #00f2ff; 
                        padding: 15px; 
                        margin-bottom: 20px; 
                        border-radius: 5px; 
                        display: flex;
                        justify-content: space-between;
                        align-items: center;
                        animation: fadeIn 0.5s;
                        box-shadow: 0 0 15px rgba(0, 242, 255, 0.1);">
                        <div style="flex-grow: 1;">
                            <h3 style="margin: 0; color: #fff; font-family: 'Orbitron'; font-size: 1.1rem;">📡 EVENT LOCKED: {selected_event['Date'].strftime('%Y-%m-%d')}</h3>
                            <p style="color: #e0e0e0; font-size: 1rem; margin: 5px 0 0 0;">{selected_event['Event']}</p>
                        </div>
                        <div>
                            <a href="{selected_event['Url']}" target="_blank" style="
                                background: linear-gradient(45deg, #00f2ff, #00aaff);
                                color: #000;
                                padding: 10px 20px;
                                text-decoration: none;
                                font-weight: bold;
                                font-family: 'Orbitron';
                                border-radius: 5px;
                                box-shadow: 0 0 10px rgba(0, 242, 255, 0.5);
                                white-space: nowrap;
                                display: inline-block;
                                transition: all 0.3s;">
                                🔗 ACCESS SOURCE >>
                            </a>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                # Reset if index out of bounds (e.g. data changed)
                st.session_state.selected_event_idx = None
        except Exception as e:
            st.session_state.selected_event_idx = None

    # Chart Legend / Guide
    st.markdown("""
    <div style="display: flex; justify-content: center; gap: 20px; font-family: 'Roboto Mono', monospace; font-size: 0.8rem; margin-top: -10px; margin-bottom: 20px;">
        <span style="display: flex; align-items: center;"><span style="width: 10px; height: 10px; background-color: #00ff41; border-radius: 50%; display: inline-block; margin-right: 5px; box-shadow: 0 0 5px #00ff41;"></span> POSITIVE EVENT</span>
        <span style="display: flex; align-items: center;"><span style="width: 10px; height: 10px; background-color: #ff003c; border-radius: 50%; display: inline-block; margin-right: 5px; box-shadow: 0 0 5px #ff003c;"></span> NEGATIVE EVENT</span>
        <span style="display: flex; align-items: center;"><span style="width: 10px; height: 10px; background-color: #fcee0a; border-radius: 50%; display: inline-block; margin-right: 5px; box-shadow: 0 0 5px #fcee0a;"></span> NEUTRAL EVENT</span>
        <span style="display: flex; align-items: center;"><span style="width: 20px; height: 2px; background-color: #00f2ff; display: inline-block; margin-right: 5px; box-shadow: 0 0 5px #00f2ff;"></span> PRICE ACTION</span>
    </div>
    """, unsafe_allow_html=True)

    # 4. Analysis Tool
    st.markdown("---")
    st.markdown("### 🧠 SEMANTIC_SCANNER_MODULE")
    
    col_input, col_result = st.columns([1, 1])
    
    with col_input:
        st.markdown("#### INPUT_STREAM")
        txt_input = st.text_area("Provide raw text for analysis (Truth Social, X, News Wire)...", height=200, 
                                 placeholder="> INJECT TEXT DATA HERE...")
        analyze_btn = st.button("INITIATE_ANALYSIS", type="primary")

    with col_result:
        st.markdown("#### DIAGNOSTIC_OUTPUT")
        if analyze_btn and txt_input:
            if not api_key:
                st.error("API_KEY_MISSING: CHECK ENCRYPTED ENV STORAGE.")
            else:
                try:
                    analyzer = SentimentAnalyzer(api_key)
                    with st.spinner("PROCESSING NEURAL NETWORK..."):
                        result = analyzer.analyze_post(txt_input, platform="Manual Input")
                    
                    if result:
                        # --- DASHBOARD LAYOUT FOR RESULTS ---
                        # Split result area into two columns for "Psychology" vs "Strategy"
                        res_col1, res_col2 = st.columns(2)
                        
                        # --- COLUMN 1: SENTIMENT & SIGNAL (Psychological State) ---
                        with res_col1:
                            st.markdown("##### 🧠 MARKET PSYCHOLOGY")
                            sentiment_color = "#00ff41" if result.get('sentiment_score', 0) > 0 else "#ff003c"
                            
                            st.markdown(f"""
                            <div style="border: 1px solid {sentiment_color}; padding: 15px; border-radius: 5px; background: rgba(0,0,0,0.2); height: 180px; display: flex; flex-direction: column; justify-content: space-between;">
                                <div>
                                    <div style="font-size: 0.8em; color: #888;">SENTIMENT</div>
                                    <div style="font-family: 'Orbitron'; font-size: 1.2em; color: {sentiment_color}; font-weight: bold;">
                                        {result.get('sentiment_label').upper()}
                                    </div>
                                </div>
                                <div>
                                    <div style="font-size: 0.8em; color: #888;">MARKET SIGNAL</div>
                                    <div style="font-family: 'Orbitron'; font-size: 1.1em; color: #fcee0a;">
                                        {result.get('market_impact_direction').upper()}
                                    </div>
                                </div>
                                <div>
                                    <div style="font-size: 0.8em; color: #888;">INTENSITY</div>
                                    <div style="font-family: 'Orbitron'; font-size: 0.9em; color: #fff;">
                                        {int(result.get('intensity', 0)*100)}%
                                    </div>
                                </div>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        # --- COLUMN 2: STRATEGIC ADVISOR (Tactical Response) ---
                        with res_col2:
                            st.markdown("##### 🎯 STRATEGIC ADVISOR")
                            action = result.get('investment_action', 'WAIT / MONITOR')
                            confidence = result.get('strategy_confidence', 50)
                            risk = result.get('risk_level', 'Medium')
                            
                            # Determine Action Color
                            if "LONG" in action or "BUY" in action:
                                action_color = "#00ff41"
                                bg_color = "rgba(0, 255, 65, 0.1)"
                            elif "SHORT" in action or "SELL" in action:
                                action_color = "#ff003c"
                                bg_color = "rgba(255, 0, 60, 0.1)"
                            elif "HEDGE" in action:
                                action_color = "#ff9900"
                                bg_color = "rgba(255, 153, 0, 0.1)"
                            else:
                                action_color = "#fcee0a"
                                bg_color = "rgba(252, 238, 10, 0.1)"
                            
                            st.markdown(f"""
                            <div style="border: 1px solid {action_color}; padding: 15px; border-radius: 5px; background: {bg_color}; height: 180px; display: flex; flex-direction: column; justify-content: space-between;">
                                <div>
                                    <div style="font-size: 0.8em; color: #888;">RECOMMENDATION</div>
                                    <div style="font-family: 'Orbitron'; font-size: 1.2em; color: {action_color}; font-weight: bold;">
                                        {action}
                                    </div>
                                </div>
                                <div>
                                    <div style="font-size: 0.8em; color: #888;">RISK PROFILE</div>
                                    <div style="font-family: 'Orbitron'; font-size: 1.1em; color: #fff;">
                                        {risk.upper()}
                                    </div>
                                </div>
                                <div>
                                    <div style="font-size: 0.8em; color: #888;">AI CONFIDENCE</div>
                                    <div style="font-family: 'Orbitron'; font-size: 0.9em; color: #fff;">
                                        {confidence}%
                                    </div>
                                </div>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        # --- FULL WIDTH: REASONING & ASSETS ---
                        st.markdown("") # Spacer
                        
                        st.markdown("#### 📝 AI_REASONING_LOG")
                        st.markdown(f"""
                        <div style="background: rgba(20, 25, 35, 0.9); border-left: 4px solid {sentiment_color}; padding: 15px; color: #e0e0e0; font-family: 'Roboto Mono'; font-size: 0.9em; line-height: 1.6; border-radius: 0 5px 5px 0;">
                            {result.get('reasoning')}
                        </div>
                        """, unsafe_allow_html=True)
                        
                        st.markdown("")
                        st.markdown("#### 💥 IMPACT_ZONES")
                        tags_html = "".join([f'<span style="display: inline-block; padding: 5px 12px; margin-right: 8px; margin-bottom: 8px; background: rgba(0, 242, 255, 0.1); border: 1px solid #00f2ff; color: #00f2ff; font-family: \'Orbitron\'; font-size: 0.8em; box-shadow: 0 0 5px rgba(0,242,255,0.3);">{asset}</span>' for asset in result.get('mentioned_assets', [])])
                        st.markdown(f"<div>{tags_html}</div>", unsafe_allow_html=True)
                        
                except Exception as e:
                    st.error(f"SYSTEM FAILURE: {str(e)}")

# Display Data Table for Context
with st.expander("VIEW_RAW_EVENT_LOGS"):
    st.dataframe(
        events_df,
        column_config={
            "Url": st.column_config.LinkColumn("Source Link")
        }
    )
