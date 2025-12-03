import streamlit as st
import pandas as pd
import plotly.express as px
from processors.data_processor import DataProcessor
from visualizers.threat_map import ThreatMapVisualizer
from visualizers.trend_chart import TrendChartVisualizer
import time

# Page configuration
st.set_page_config(
    page_title="Cyber Threat Intelligence Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #ff4b4b;
        text-align: center;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #ff4b4b;
    }
</style>
""", unsafe_allow_html=True)

class ThreatIntelligenceDashboard:
    def __init__(self):
        self.processor = DataProcessor()
        self.threat_map = ThreatMapVisualizer()
        self.trend_chart = TrendChartVisualizer()
        self.data = None
    
    def load_data(self):
        """Load and process data"""
        with st.spinner('Collecting and processing threat intelligence data...'):
            self.data = self.processor.collect_and_process_data()
        
        if self.data is not None and not self.data.empty:
            st.success(f"Successfully loaded {len(self.data)} threat records")
        else:
            st.warning("No data available. Please check your API credentials and try again.")
    
    def display_header(self):
        """Display dashboard header"""
        st.markdown('<h1 class="main-header">🛡️ Cyber Threat Intelligence Dashboard</h1>', unsafe_allow_html=True)
        st.markdown("---")
    
    def display_metrics(self):
        """Display key metrics"""
        if self.data is None or self.data.empty:
            return
        
        summary = self.processor.generate_summary_report()
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Threats", summary.get('total_tweets', 0))
        
        with col2:
            st.metric("Malicious IPs", summary.get('total_malicious_ips', 0))
        
        with col3:
            st.metric("High Confidence Threats", summary.get('high_confidence_threats', 0))
        
        with col4:
            top_country = list(summary.get('top_countries', {}).keys())[0] if summary.get('top_countries') else "N/A"
            st.metric("Top Threat Country", top_country)
    
    def display_threat_map(self):
        """Display threat map visualization"""
        st.subheader("🌍 Global Threat Map")
        
        if self.data is None or self.data.empty:
            st.info("No data available for threat map")
            return
        
        map_type = st.radio("Map Type", ["Plotly Choropleth", "Folium Interactive"], horizontal=True)
        
        if map_type == "Plotly Choropleth":
            fig = self.threat_map.create_plotly_map(self.data)
            if fig:
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.error("Could not generate threat map")
        else:
            folium_map = self.threat_map.create_folium_map(self.data)
            if folium_map:
                # For Streamlit, we need to use folium_static
                from streamlit_folium import folium_static
                folium_static(folium_map)
            else:
                st.error("Could not generate interactive map")
    
    def display_trends(self):
        """Display trend visualizations"""
        st.subheader("📈 Threat Trends & Analysis")
        
        if self.data is None or self.data.empty:
            st.info("No data available for trend analysis")
            return
        
        col1, col2 = st.columns(2)
        
        with col1:
            timeline_fig = self.trend_chart.create_threat_timeline(self.data)
            if timeline_fig:
                st.plotly_chart(timeline_fig, use_container_width=True)
        
        with col2:
            threat_type_fig = self.trend_chart.create_threat_type_chart(self.data)
            if threat_type_fig:
                st.plotly_chart(threat_type_fig, use_container_width=True)
        
        col3, col4 = st.columns(2)
        
        with col3:
            confidence_fig = self.trend_chart.create_confidence_score_distribution(self.data)
            if confidence_fig:
                st.plotly_chart(confidence_fig, use_container_width=True)
        
        with col4:
            country_fig = self.trend_chart.create_country_threat_chart(self.data)
            if country_fig:
                st.plotly_chart(country_fig, use_container_width=True)
    
    def display_raw_data(self):
        """Display raw data table"""
        st.subheader("📊 Raw Threat Data")
        
        if self.data is None or self.data.empty:
            st.info("No data available to display")
            return
        
        # Show filtered view of data
        columns_to_show = ['created_at', 'keyword', 'text', 'ip_address', 
                          'abuse_confidence_score', 'country_name', 'isp']
        available_columns = [col for col in columns_to_show if col in self.data.columns]
        
        st.dataframe(self.data[available_columns].head(100), use_container_width=True)
    
    def display_summary_report(self):
        """Display detailed summary report"""
        st.subheader("📋 Threat Intelligence Summary")
        
        if self.data is None or self.data.empty:
            st.info("No data available for summary report")
            return
        
        summary = self.processor.generate_summary_report()
        
        st.json(summary)
    
    def run(self):
        """Run the dashboard"""
        self.display_header()
        
        # Sidebar
        st.sidebar.title("Dashboard Controls")
        
        if st.sidebar.button("🔄 Refresh Data"):
            self.load_data()
        
        st.sidebar.markdown("---")
        st.sidebar.info("""
        **About this Dashboard:**
        - Collects real-time cyber threat intelligence from Twitter
        - Validates IP addresses with AbuseIPDB
        - Visualizes global threat landscape
        - Monitors threat trends over time
        """)
        
        # Load data on initial run
        if self.data is None:
            self.load_data()
        
        # Display dashboard components
        self.display_metrics()
        self.display_threat_map()
        self.display_trends()
        self.display_raw_data()
        self.display_summary_report()

# Run the dashboard
if __name__ == "__main__":
    dashboard = ThreatIntelligenceDashboard()
    dashboard.run()