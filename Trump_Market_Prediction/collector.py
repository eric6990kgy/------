import time

class SocialMediaCollector:
    def __init__(self):
        self.sources = ["Truth Social", "X (Twitter)"]

    def fetch_latest_posts(self, limit=1):
        """
        In a real scenario, this would connect to an API or scraper.
        For this prototype, we will return a mock post or ask for user input if running interactively.
        """
        # Mock data for demonstration
        mock_posts = [
            {
                "platform": "Truth Social",
                "author": "Donald J. Trump",
                "content": "BITCOIN IS GOING TO THE MOON! WE MUST PROTECT OUR CRYPTO INDUSTRY AGAINST THE CRACKDOWN. USA FIRST!",
                "timestamp": time.time()
            }
        ]
        return mock_posts[:limit]

    def manual_input(self):
        """Allows user to input text manually for testing."""
        print("\n--- Enter a simulated social media post ---")
        content = input("Post Content: ")
        platform = input("Platform (Defaut: Truth Social): ") or "Truth Social"
        return [{
            "platform": platform,
            "author": "Donald J. Trump", 
            "content": content,
            "timestamp": time.time()
        }]
