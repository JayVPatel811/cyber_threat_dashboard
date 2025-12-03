import requests
import pandas as pd
import logging
import time
from config.settings import ABUSEIPDB_API_KEY, CHECK_IP_DAYS

logger = logging.getLogger(__name__)

class AbuseIPDBCollector:
    def __init__(self):
        self.api_key = ABUSEIPDB_API_KEY
        self.base_url = "https://api.abuseipdb.com/api/v2"
        self.headers = {
            'Key': self.api_key,
            'Accept': 'application/json'
        }
        self.checked_ips = {}
    
    def check_ip_abuse(self, ip_address):
        """Check if an IP address is reported as abusive"""
        if ip_address in self.checked_ips:
            return self.checked_ips[ip_address]
        
        try:
            params = {
                'ipAddress': ip_address,
                'maxAgeInDays': CHECK_IP_DAYS,
                'verbose': True
            }
            
            response = requests.get(
                f"{self.base_url}/check",
                headers=self.headers,
                params=params
            )
            
            if response.status_code == 200:
                data = response.json()['data']
                ip_info = {
                    'ip_address': data['ipAddress'],
                    'is_public': data['isPublic'],
                    'ip_version': data['ipVersion'],
                    'is_whitelisted': data['isWhitelisted'],
                    'abuse_confidence_score': data['abuseConfidenceScore'],
                    'country_code': data['countryCode'],
                    'country_name': data['countryName'],
                    'usage_type': data.get('usageType', 'Unknown'),
                    'isp': data.get('isp', 'Unknown'),
                    'domain': data.get('domain', 'Unknown'),
                    'total_reports': data['totalReports'],
                    'num_distinct_users': data['numDistinctUsers'],
                    'last_reported_at': data.get('lastReportedAt'),
                    'categories': data.get('reports', [])
                }
                
                self.checked_ips[ip_address] = ip_info
                logger.info(f"Checked IP {ip_address}: Score {ip_info['abuse_confidence_score']}")
                return ip_info
            else:
                logger.error(f"Error checking IP {ip_address}: {response.status_code}")
                return None
                
        except Exception as e:
            logger.error(f"Exception checking IP {ip_address}: {str(e)}")
            return None
    
    def check_multiple_ips(self, ip_list):
        """Check multiple IP addresses for abuse"""
        results = []
        for ip in ip_list:
            result = self.check_ip_abuse(ip)
            if result:
                results.append(result)
            time.sleep(0.5)  # Rate limiting
        
        return results
    
    def get_abuse_dataframe(self):
        """Return abuse data as pandas DataFrame"""
        return pd.DataFrame(list(self.checked_ips.values()))