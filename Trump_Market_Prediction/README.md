# 🦅 Trump Market Impact Monitor

**Real-time correlation analysis between political speech and financial assets.**

This application is designed to analyze how social media posts, speeches, and news related to high-profile political figures (specifically Donald Trump) impact various financial markets. It combines real-time financial data with AI-powered semantic analysis to provide actionable insights.

![App Screenshot](https://via.placeholder.com/800x400?text=Trump+Market+Monitor+Dashboard)

## 🚀 Key Features

*   **Cyberpunk / Sci-Fi Dashboard**: A fully immersive, high-tech interface with neon styling and interactive elements.
*   **Multi-Asset Tracking**: Monitor correlations across:
    *   S&P 500 (`^GSPC`)
    *   Bitcoin (`BTC-USD`)
    *   Gold (`GC=F`)
    *   Trump Media (`DJT`)
    *   US 10Y Treasury Bonds (`^TNX`)
    *   Crude Oil (`CL=F`)
    *   Tesla (`TSLA`)
*   **Interactive Timeline**: Visualize asset price history overlaid with key political events.
    *   🟢 **Green Markers**: Positive Sentiment Events
    *   🔴 **Red Markers**: Negative Sentiment Events
    *   🟡 **Yellow Markers**: Neutral Events
*   **AI Semantic Scanner**:
    *   Input raw text (Tweets, Truth Social posts, News).
    *   **GPT-4o Analysis**: Get instant sentiment scoring, market signal predictions (Bullish/Bearish), and affected asset identification.
    *   **Simulation Mode**: Automatic fallback to a keyword-based heuristic engine if API limits are reached.

## 🛠️ Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/yourusername/trump-market-prediction.git
    cd trump-market-prediction
    ```

2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Environment Setup**:
    *   Create a `.env` file in the root directory.
    *   Add your OpenAI API Key:
        ```env
        OPENAI_API_KEY=your-api-key-here
        ```
    *   *(Note: If no API key is provided, the app will run in Demo/Simulation mode)*

## 🖥️ Usage

Run the Streamlit application:

```bash
streamlit run app.py
```

Open your browser to `http://localhost:8501`.

## 📂 Project Structure

*   `app.py`: Main application entry point and UI logic (Streamlit).
*   `analyzer.py`: AI analysis module handling OpenAI API calls and Simulation Mode logic.
*   `market.py`: Financial data fetching utility using `yfinance`.
*   `collector.py`: (Prototype) Module for scraping/collecting social media posts.

## 🎨 Design System

The application uses a custom CSS injection to achieve the "Tech/Sci-Fi" aesthetic:
*   **Font**: Orbitron (Headers) & Roboto Mono (Data).
*   **Palette**: Deep Navy (`#050510`), Neon Cyan (`#00f2ff`), and Matrix Green (`#00ff41`).
*   **Components**: Glowing borders, glassmorphism cards, and high-contrast inputs.

---
*Disclaimer: This tool is for educational and demonstration purposes only. It does not constitute financial advice.*
