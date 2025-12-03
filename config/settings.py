import os
from dotenv import load_dotenv

load_dotenv()

# Twitter API Configuration
TWITTER_BEARER_TOKEN = os.getenv('TWITTER_BEARER_TOKEN')
TWITTER_API_KEY = os.getenv('TWITTER_API_KEY')
TWITTER_API_SECRET = os.getenv('TWITTER_API_SECRET')
TWITTER_ACCESS_TOKEN = os.getenv('TWITTER_ACCESS_TOKEN')
TWITTER_ACCESS_SECRET = os.getenv('TWITTER_ACCESS_SECRET')

# AbuseIPDB Configuration
ABUSEIPDB_API_KEY = os.getenv('ABUSEIPDB_API_KEY')

# App Configuration
CYBERSECURITY_KEYWORDS = [
    'malware', 'ransomware', 'phishing', 'cyberattack', 
    'databreach', 'hacking', 'infosec', 'cybersecurity',
    'threatintel', 'iotsecurity', 'zeroday', 'apt'
]

DATABASE_PATH = 'data/threat_intelligence.db'
MAX_TWEETS_PER_KEYWORD = 100
CHECK_IP_DAYS = 30  # Check IPs reported in last 30 days