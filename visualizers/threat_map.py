import folium
from folium.plugins import HeatMap
import plotly.express as px
import pandas as pd
import logging

logger = logging.getLogger(__name__)

class ThreatMapVisualizer:
    def __init__(self):
        self.map = None
    
    def create_folium_map(self, data):
        """Create an interactive Folium map with threat data"""
        try:
            # Create base map
            self.map = folium.Map(location=[20, 0], zoom_start=2)
            
            # Filter data with location information
            geo_data = data.dropna(subset=['country_name'])
            
            # Add markers for high-confidence threats
            high_risk_data = geo_data[geo_data['abuse_confidence_score'] > 75]
            
            for _, row in high_risk_data.iterrows():
                # Use country center coordinates (in real implementation, you'd use actual coordinates)
                popup_text = f"""
                <b>IP:</b> {row.get('ip_address', 'N/A')}<br>
                <b>Threat Score:</b> {row.get('abuse_confidence_score', 'N/A')}<br>
                <b>Country:</b> {row.get('country_name', 'N/A')}<br>
                <b>ISP:</b> {row.get('isp', 'N/A')}<br>
                <b>Reports:</b> {row.get('total_reports', 'N/A')}
                """
                
                folium.CircleMarker(
                    location=[self._get_lat_from_country(row.get('country_name')), 
                            self._get_lon_from_country(row.get('country_name'))],
                    radius=row.get('abuse_confidence_score', 10) / 10,
                    popup=folium.Popup(popup_text, max_width=300),
                    color='red',
                    fill=True,
                    fillColor='red'
                ).add_to(self.map)
            
            return self.map
        
        except Exception as e:
            logger.error(f"Error creating Folium map: {str(e)}")
            return None
    
    def create_plotly_map(self, data):
        """Create an interactive Plotly choropleth map"""
        try:
            # Aggregate data by country
            country_counts = data['country_name'].value_counts().reset_index()
            country_counts.columns = ['country', 'threat_count']
            
            fig = px.choropleth(
                country_counts,
                locations='country',
                locationmode='country names',
                color='threat_count',
                hover_name='country',
                color_continuous_scale='reds',
                title='Global Cyber Threat Distribution'
            )
            
            fig.update_layout(geo=dict(showframe=False, showcoastlines=True))
            return fig
        
        except Exception as e:
            logger.error(f"Error creating Plotly map: {str(e)}")
            return None
    
    def _get_lat_from_country(self, country_name):
        """Helper to get latitude from country name (simplified)"""
        # In production, you'd use a proper geocoding service
        country_coords = {
            'United States': 39.8283,
            'China': 35.8617,
            'Russia': 61.5240,
            'Germany': 51.1657,
            'United Kingdom': 55.3781,
        }
        return country_coords.get(country_name, 20)
    
    def _get_lon_from_country(self, country_name):
        """Helper to get longitude from country name (simplified)"""
        country_coords = {
            'United States': -98.5795,
            'China': 104.1954,
            'Russia': 105.3188,
            'Germany': 10.4515,
            'United Kingdom': -3.4360,
        }
        return country_coords.get(country_name, 0)