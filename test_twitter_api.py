# test_twitter_api.py
import tweepy
import os
from dotenv import load_dotenv

load_dotenv()

def test_twitter_api():
    bearer_token = os.getenv('TWITTER_BEARER_TOKEN')
    
    if not bearer_token:
        print("❌ TWITTER_BEARER_TOKEN not found in .env file")
        return False
    
    print(f"Bearer Token (first 20 chars): {bearer_token[:20]}...")
    
    try:
        # Method 1: Using Bearer Token (Recommended for v2)
        client = tweepy.Client(bearer_token=bearer_token)
        
        # Try to get a single tweet to test authentication
        response = client.get_tweet(id="20")  # Using a known tweet ID
        
        if response.data:
            print("✅ Twitter API v2 authentication successful!")
            print(f"Test tweet text: {response.data.text[:50]}...")
            return True
        else:
            print("❌ Could not fetch tweet. Check your permissions.")
            return False
            
    except tweepy.errors.Unauthorized as e:
        print(f"❌ Unauthorized: {e}")
        print("Check your Bearer Token. It might be:")
        print("1. Incorrect/expired")
        print("2. From wrong API version (needs v2)")
        print("3. Missing 'Read' permissions")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    test_twitter_api()