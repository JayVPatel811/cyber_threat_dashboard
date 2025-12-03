import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class TrendChartVisualizer:
    def __init__(self):
        pass
    
    def create_threat_timeline(self, data):
        """Create timeline of threat mentions"""
        try:
            if 'created_at' not in data.columns:
                return None
            
            data['date'] = pd.to_datetime(data['created_at']).dt.date
            timeline = data.groupby('date').size().reset_index()
            timeline.columns = ['date', 'threat_count']
            
            fig = px.line(
                timeline,
                x='date',
                y='threat_count',
                title='Cyber Threat Mentions Over Time',
                labels={'date': 'Date', 'threat_count': 'Number of Threats'}
            )
            
            return fig
        
        except Exception as e:
            logger.error(f"Error creating threat timeline: {str(e)}")
            return None
    
    def create_threat_type_chart(self, data):
        """Create chart showing distribution of threat types"""
        try:
            threat_counts = data['keyword'].value_counts().reset_index()
            threat_counts.columns = ['threat_type', 'count']
            
            fig = px.bar(
                threat_counts,
                x='threat_type',
                y='count',
                title='Distribution of Cyber Threat Types',
                color='count',
                color_continuous_scale='reds'
            )
            
            return fig
        
        except Exception as e:
            logger.error(f"Error creating threat type chart: {str(e)}")
            return None
    
    def create_confidence_score_distribution(self, data):
        """Create distribution chart of abuse confidence scores"""
        try:
            if 'abuse_confidence_score' not in data.columns:
                return None
            
            fig = px.histogram(
                data,
                x='abuse_confidence_score',
                title='Distribution of Abuse Confidence Scores',
                nbins=20,
                color_discrete_sequence=['red']
            )
            
            return fig
        
        except Exception as e:
            logger.error(f"Error creating confidence score distribution: {str(e)}")
            return None
    
    def create_country_threat_chart(self, data):
        """Create bar chart of threats by country"""
        try:
            if 'country_name' not in data.columns:
                return None
            
            country_threats = data['country_name'].value_counts().head(10).reset_index()
            country_threats.columns = ['country', 'threat_count']
            
            fig = px.bar(
                country_threats,
                x='country',
                y='threat_count',
                title='Top 10 Countries by Cyber Threats',
                color='threat_count',
                color_continuous_scale='reds'
            )
            
            return fig
        
        except Exception as e:
            logger.error(f"Error creating country threat chart: {str(e)}")
            return None