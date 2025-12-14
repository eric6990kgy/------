import os
import json
from openai import OpenAI
from datetime import datetime

class SentimentAnalyzer:
    def __init__(self, api_key):
        self.client = OpenAI(api_key=api_key)

    def analyze_post(self, post_content, platform="Unknown"):
        """
        Uses OpenAI API to analyze the sentiment, stance, and potential market impact of a post.
        """
        system_prompt = """
        You are a financial sentiment analysis expert specializing in political impact on financial markets.
        Analyze the following social media post by a high-profile political figure (e.g., Donald Trump).
        
        Output the result in strict JSON format with the following keys:
        - sentiment_score: float (-1.0 to 1.0)
        - sentiment_label: string ("Positive", "Neutral", "Negative")
        - intensity: float (0.0 to 1.0)
        - topics: list of strings
        - mentioned_assets: list of strings
        - market_impact_direction: string ("Bullish", "Bearish", "Neutral", "Volatile")
        - risk_level: string ("High", "Medium", "Low")
        - investment_action: string ("LONG / BUY", "SHORT / SELL", "HODL / WAIT", "HEDGE / PROTECT")
        - strategy_confidence: integer (0-100)
        - reasoning: string
        """

        user_prompt = f"Platform: {platform}\nPost Content: {post_content}"

        try:
            response = self.client.chat.completions.create(
                model="gpt-4o",  # Or gpt-3.5-turbo if cost is a concern
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                response_format={"type": "json_object"},
                temperature=0.3
            )
            
            result = json.loads(response.choices[0].message.content)
            result['analyzed_at'] = datetime.now().isoformat()
            return result

        except Exception as e:
            print(f"API Error (Switching to Simulation Mode): {e}")
            
            # --- FALLBACK / SIMULATION MODE ---
            # Create a realistic response based on keywords for demo purposes
            text_lower = post_content.lower()
            
            # Defaults
            sentiment_score = 0.0
            sentiment_label = "Neutral"
            market_impact = "Neutral"
            assets = ["S&P 500"]
            reasoning = "Analysis simulation: No specific strong keywords detected in the mock mode."
            investment_action = "HODL / WAIT"
            strategy_confidence = 50
            
            # Extended Heuristics for Demo Mode
            if any(w in text_lower for w in ["crypto", "bitcoin", "btc", "coin", "blockchain"]):
                sentiment_score = 0.85
                sentiment_label = "Positive"
                market_impact = "Bullish"
                assets = ["Bitcoin", "Ethereum", "Crypto Related Stocks"]
                reasoning = "Simulation: Detected pro-crypto rhetoric. Historical data suggests positive correlation with digital asset prices."
                investment_action = "LONG / BUY"
                strategy_confidence = 85
            
            elif any(w in text_lower for w in ["tariff", "tax", "duty", "trade war", "embargo"]):
                sentiment_score = -0.6
                sentiment_label = "Negative"
                market_impact = "Bearish"
                assets = ["S&P 500", "Manufacturing Sector", "Import/Export"]
                reasoning = "Simulation: Trade restriction keywords detected. Markets often react negatively to protectionist policies due to fear of supply chain disruption."
                investment_action = "HEDGE / PROTECT"
                strategy_confidence = 75
            
            elif any(w in text_lower for w in ["china", "mexico", "border", "foreign", "russia"]):
                sentiment_score = -0.3
                sentiment_label = "Neutral/Negative"
                market_impact = "Volatile"
                assets = ["Global Equities", "Forex (USD/CNY)", "Emerging Markets"]
                reasoning = "Simulation: Geopolitical keywords detected. Such statements typically introduce uncertainty and volatility in global markets."
                investment_action = "HODL / WAIT"
                strategy_confidence = 60
            
            elif any(w in text_lower for w in ["oil", "energy", "drill", "gas", "fuel"]):
                sentiment_score = 0.5
                sentiment_label = "Positive"
                market_impact = "Sector Specific"
                assets = ["Crude Oil", "Energy Sector (XLE)", "Natural Gas"]
                reasoning = "Simulation: Energy policy keywords detected. 'Drill baby drill' rhetoric historically boosts traditional energy stocks."
                investment_action = "LONG / BUY"
                strategy_confidence = 80
            
            elif any(w in text_lower for w in ["inflation", "fed", "rates", "powell", "interest"]):
                sentiment_score = -0.4
                sentiment_label = "Negative"
                market_impact = "Bearish"
                assets = ["Treasury Bonds", "Tech Stocks", "Gold"]
                reasoning = "Simulation: Monetary policy keywords detected. Concerns about inflation or rates usually pressure growth stocks and bonds."
                investment_action = "SHORT / SELL"
                strategy_confidence = 70

            elif any(w in text_lower for w in ["great", "high", "jobs", "record", "growth", "best"]):
                sentiment_score = 0.6
                sentiment_label = "Positive"
                market_impact = "Bullish"
                reasoning = "Simulation: General optimism regarding economic growth or jobs numbers typically lifts investor sentiment."
                investment_action = "LONG / BUY"
                strategy_confidence = 65
            
            # Fallback for no specific keywords (Randomized for variety in Demo)
            else:
                import random
                scenarios = [
                    {
                        "score": 0.2, "label": "Neutral", "impact": "Stable", 
                        "reasoning": "Simulation: Semantic complexity is high. No direct correlation to immediate market movers detected.",
                        "action": "HODL / WAIT", "conf": 40
                    },
                    {
                        "score": -0.4, "label": "Negative", "impact": "Bearish", 
                        "reasoning": "Simulation: Detected subtle undertones of uncertainty. Algorithms predict potential short-term hesitation.",
                        "action": "HEDGE / PROTECT", "conf": 55
                    },
                    {
                        "score": 0.5, "label": "Positive", "impact": "Bullish", 
                        "reasoning": "Simulation: General sentiment appears constructive. algorithmic trading models may interpret this as a signal for stability.",
                        "action": "LONG / BUY", "conf": 60
                    }
                ]
                bg = random.choice(scenarios)
                sentiment_score = bg["score"]
                sentiment_label = bg["label"]
                market_impact = bg["impact"]
                reasoning = bg["reasoning"]
                investment_action = bg["action"]
                strategy_confidence = bg["conf"]
            
            mock_result = {
                "sentiment_score": sentiment_score,
                "sentiment_label": sentiment_label,
                "intensity": 0.75,
                "topics": ["Simulation", "Politics", "Economy"],
                "mentioned_assets": assets,
                "market_impact_direction": market_impact,
                "risk_level": "Medium",
                "investment_action": investment_action,
                "strategy_confidence": strategy_confidence,
                "reasoning": f"[DEMO MODE] {reasoning}",
                "analyzed_at": datetime.now().isoformat()
            }
            return mock_result
