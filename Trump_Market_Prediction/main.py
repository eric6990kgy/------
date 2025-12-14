import os
import sys
import time
from dotenv import load_dotenv
from analyzer import SentimentAnalyzer
from market import MarketDataFetcher
from collector import SocialMediaCollector

def main():
    # Load environment variables
    load_dotenv()
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Error: OPENAI_API_KEY not found in environment variables.")
        print("Please create a .env file with your API key.")
        sys.exit(1)

    print("Initializing Trump Market Prediction System...")
    
    analyzer = SentimentAnalyzer(api_key)
    market = MarketDataFetcher()
    collector = SocialMediaCollector()

    print("\n--- Market Status (Before Analysis) ---")
    summary = market.get_market_summary()
    for asset, price in summary.items():
        print(f"{asset}: ${price:,.2f}" if price else f"{asset}: Data Unavailable")

    # Interactive Loop
    while True:
        print("\nOptions:")
        print("1. Analyze Mock/Test Post")
        print("2. Enter Manual Post")
        print("3. Exit")
        
        choice = input("Select an option: ")
        
        posts = []
        if choice == "1":
            posts = collector.fetch_latest_posts()
        elif choice == "2":
            posts = collector.manual_input()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice.")
            continue

        if not posts:
            print("No posts found.")
            continue

        for post in posts:
            print("\n" + "="*50)
            print(f"Analyzing Post by {post['author']} on {post['platform']}")
            print(f"Content: {post['content']}")
            print("-" * 50)
            
            analysis = analyzer.analyze_post(post['content'], post['platform'])
            
            if analysis:
                print("\n--- Semantic Analysis Result ---")
                print(f"Sentiment: {analysis.get('sentiment_label')} (Score: {analysis.get('sentiment_score')})")
                print(f"Intensity: {analysis.get('intensity')}")
                print(f"Market Impact Prediction: {analysis.get('market_impact_direction')}")
                print(f"Risk Level: {analysis.get('risk_level')}")
                print(f"Mentioned Assets: {', '.join(analysis.get('mentioned_assets', []))}")
                print(f"Reasoning: {analysis.get('reasoning')}")
                
                print("\n--- Relevant Market Data ---")
                # In a real system, we would fetch price changes specifically for mentioned assets
                # For now, we show current context
                
                # Check mentioned assets against our tracked list
                mentioned = [m.lower() for m in analysis.get('mentioned_assets', [])]
                found_asset = False
                for asset_name, ticker in market.tickers.items():
                    # Simple fuzzy match
                    if asset_name.lower() in mentioned or \
                       any(word in mentioned for word in asset_name.lower().split()):
                        price = market.get_current_price(ticker)
                        print(f"-> {asset_name}: ${price:,.2f}" if price else f"-> {asset_name}: Data Unavailable")
                        found_asset = True
                
                if not found_asset:
                    print("(No direct price feed overlap found for mentioned assets, showing general market context)")
                    for asset, price in summary.items():
                        print(f"{asset}: ${price:,.2f}" if price else f"{asset}: N/A")

            print("="*50 + "\n")

if __name__ == "__main__":
    main()
