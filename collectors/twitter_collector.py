import tweepy
import pandas as pd
import re
import logging
from datetime import datetime
from config.settings import TWITTER_BEARER_TOKEN, CYBERSECURITY_KEYWORDS, MAX_TWEETS_PER_KEYWORD

logger = logging.getLogger(__name__)

class TwitterCollector:
    def __init__(self):
        self.client = tweepy.Client(bearer_token=TWITTER_BEARER_TOKEN)
        self.tweets_data = []
    
    def get_tweets(self, keyword, count=MAX_TWEETS_PER_KEYWORD):
        """Fetch tweets for a specific keyword"""
        try:
            tweets = self.client.search_recent_tweets(
                query=f"{keyword} -is:retweet lang:en",
                tweet_fields=['created_at', 'author_id', 'public_metrics', 'context_annotations'],
                max_results=min(count, 100)
            )
            
            if tweets.data:
                for tweet in tweets.data:
                    tweet_info = {
                        'id': tweet.id,
                        'text': tweet.text,
                        'created_at': tweet.created_at,
                        'author_id': tweet.author_id,
                        'retweet_count': tweet.public_metrics['retweet_count'],
                        'like_count': tweet.public_metrics['like_count'],
                        'reply_count': tweet.public_metrics['reply_count'],
                        'quote_count': tweet.public_metrics['quote_count'],
                        'keyword': keyword
                    }
                    self.tweets_data.append(tweet_info)
            
            logger.info(f"Collected {len(tweets.data) if tweets.data else 0} tweets for keyword: {keyword}")
            return self.tweets_data
            
        except Exception as e:
            logger.error(f"Error fetching tweets for {keyword}: {str(e)}")
            return []
    
    def collect_all_keywords(self):
        """Collect tweets for all cybersecurity keywords"""
        all_tweets = []
        for keyword in CYBERSECURITY_KEYWORDS:
            tweets = self.get_tweets(keyword)
            all_tweets.extend(tweets)
        
        logger.info(f"Total tweets collected: {len(all_tweets)}")
        return all_tweets
    
    def extract_ips(self, tweet_text):
        """Extract IP addresses from tweet text using regex"""
        ip_pattern = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'
        ips = re.findall(ip_pattern, tweet_text)
        return ips
    
    def extract_domains(self, tweet_text):
        """Extract domains from tweet text using regex"""
        domain_pattern = r'\b[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.[a-zA-Z]{2,}\b'
        domains = re.findall(domain_pattern, tweet_text)
        return domains
    
    def get_tweets_dataframe(self):
        """Return collected tweets as pandas DataFrame"""
        return pd.DataFrame(self.tweets_data)