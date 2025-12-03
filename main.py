import argparse
import logging
from processors.data_processor import DataProcessor
from visualizers.threat_map import ThreatMapVisualizer
from visualizers.trend_chart import TrendChartVisualizer
import json

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def main():
    parser = argparse.ArgumentParser(description='Cyber Threat Intelligence Dashboard')
    parser.add_argument('--collect', action='store_true', help='Collect and process data')
    parser.add_argument('--summary', action='store_true', help='Generate summary report')
    parser.add_argument('--export', type=str, help='Export data to file (CSV or JSON)')
    parser.add_argument('--dashboard', action='store_true', help='Launch Streamlit dashboard')
    
    args = parser.parse_args()
    
    processor = DataProcessor()
    
    if args.collect:
        print("Starting data collection...")
        data = processor.collect_and_process_data()
        print(f"Data collection complete. Processed {len(data) if data is not None else 0} records.")
    
    if args.summary:
        print("Generating summary report...")
        data = processor.collect_and_process_data()
        summary = processor.generate_summary_report()
        print(json.dumps(summary, indent=2))
    
    if args.export:
        data = processor.collect_and_process_data()
        if data is not None and not data.empty:
            if args.export.endswith('.csv'):
                data.to_csv(args.export, index=False)
                print(f"Data exported to {args.export}")
            elif args.export.endswith('.json'):
                data.to_json(args.export, orient='records', indent=2)
                print(f"Data exported to {args.export}")
            else:
                print("Unsupported export format. Use .csv or .json")
        else:
            print("No data to export")
    
    if args.dashboard:
        print("Starting Streamlit dashboard...")
        import subprocess
        import os
        subprocess.run(['streamlit', 'run', 'dashboard.py'])
    
    if not any(vars(args).values()):
        parser.print_help()

if __name__ == "__main__":
    main()