import pandas as pd
import logging
from datetime import datetime, timedelta
from collectors.twitter_collector import TwitterCollector
from collectors.abuseipdb_collector import AbuseIPDBCollector

logger = logging.getLogger(__name__)

class DataProcessor:
    def __init__(self):
        self.twitter_collector = TwitterCollector()
        self.abuse_collector = AbuseIPDBCollector()
        self.processed_data = pd.DataFrame()
    
    def collect_and_process_data(self):
        """Main method to collect and process all data"""
        # Collect tweets
        logger.info("Starting Twitter data collection...")
        tweets = self.twitter_collector.collect_all_keywords()
        tweets_df = self.twitter_collector.get_tweets_dataframe()
        
        if tweets_df.empty:
            logger.warning("No tweets collected")
            return pd.DataFrame()
        
        # Extract IPs and domains from tweets
        logger.info("Extracting IPs and domains from tweets...")
        tweets_df['extracted_ips'] = tweets_df['text'].apply(self.twitter_collector.extract_ips)
        tweets_df['extracted_domains'] = tweets_df['text'].apply(self.twitter_collector.extract_domains)
        
        # Flatten IP list and remove duplicates
        all_ips = []
        for ip_list in tweets_df['extracted_ips']:
            all_ips.extend(ip_list)
        unique_ips = list(set(all_ips))
        
        logger.info(f"Found {len(unique_ips)} unique IPs to check")
        
        # Check IPs with AbuseIPDB
        if unique_ips:
            logger.info("Checking IPs with AbuseIPDB...")
            abuse_results = self.abuse_collector.check_multiple_ips(unique_ips)
            abuse_df = self.abuse_collector.get_abuse_dataframe()
            
            # Merge tweet data with abuse data
            if not abuse_df.empty:
                self._merge_datasets(tweets_df, abuse_df)
            else:
                self.processed_data = tweets_df
        else:
            self.processed_data = tweets_df
        
        logger.info(f"Data processing complete. Total records: {len(self.processed_data)}")
        return self.processed_data
    
    def _merge_datasets(self, tweets_df, abuse_df):
        """Merge tweets and abuse data"""
        # Create a mapping of IP to abuse data
        ip_to_abuse = {}
        for _, row in abuse_df.iterrows():
            ip_to_abuse[row['ip_address']] = row.to_dict()
        
        # Add abuse data to tweets
        enhanced_tweets = []
        for _, tweet in tweets_df.iterrows():
            for ip in tweet['extracted_ips']:
                if ip in ip_to_abuse:
                    enhanced_tweet = tweet.to_dict()
                    enhanced_tweet.update(ip_to_abuse[ip])
                    enhanced_tweets.append(enhanced_tweet)
            
            # Also include tweets without IPs but with high threat relevance
            if not tweet['extracted_ips']:
                enhanced_tweets.append(tweet.to_dict())
        
        self.processed_data = pd.DataFrame(enhanced_tweets)
    
    def generate_summary_report(self):
        """Generate summary statistics and insights"""
        if self.processed_data.empty:
            return "No data available for summary report"
        
        summary = {
            'total_tweets': len(self.processed_data),
            'total_malicious_ips': len(self.processed_data[self.processed_data['abuse_confidence_score'] > 0]),
            'high_confidence_threats': len(self.processed_data[self.processed_data['abuse_confidence_score'] > 75]),
            'top_countries': self.processed_data['country_name'].value_counts().head(5).to_dict(),
            'top_threat_categories': self._get_top_categories(),
            'threat_timeline': self._get_threat_timeline()
        }
        
        return summary
    
    def _get_top_categories(self):
        """Extract top threat categories from abuse reports"""
        # This would need to parse the categories field from AbuseIPDB
        # For now, return keyword counts
        return self.processed_data['keyword'].value_counts().head(5).to_dict()
    
    def _get_threat_timeline(self):
        """Get threat activity over time"""
        if 'created_at' in self.processed_data.columns:
            timeline = self.processed_data.groupby(
                pd.to_datetime(self.processed_data['created_at']).dt.date
            ).size().to_dict()
            return timeline
        return {}