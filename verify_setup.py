# verify_setup.py
import os
from dotenv import load_dotenv

load_dotenv()

print("🔍 Checking your environment setup...")
print("=" * 50)

# Check Twitter
print("\n🐦 Twitter API Configuration:")
bearer_token = os.getenv('TWITTER_BEARER_TOKEN')
if bearer_token and bearer_token != "your_twitter_bearer_token_here":
    print(f"✅ Bearer Token: Found (first 10 chars: {bearer_token[:10]}...)")
else:
    print("❌ Bearer Token: NOT SET or using placeholder")
    print("   Please update your .env file with real credentials")

# Check AbuseIPDB
print("\n🛡️ AbuseIPDB Configuration:")
abuse_key = os.getenv('ABUSEIPDB_API_KEY')
if abuse_key and abuse_key != "your_abuseipdb_api_key_here":
    print(f"✅ API Key: Found (first 10 chars: {abuse_key[:10]}...)")
else:
    print("❌ API Key: NOT SET or using placeholder")

print("\n" + "=" * 50)
if all([bearer_token != "your_twitter_bearer_token_here", 
        abuse_key != "your_abuseipdb_api_key_here"]):
    print("✅ Setup looks good! Try running the dashboard again.")
else:
    print("⚠️  Please fix the missing credentials above.")