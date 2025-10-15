#!/usr/bin/env python3
"""
Test script for the Recycle Bin Forensics MCP Server
"""

import json
import sys
from pathlib import Path

# Add the current directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

from recycle_bin_server import RecycleBinAnalyzer

def test_analyzer():
    """Test the RecycleBinAnalyzer functionality"""
    print("Testing Recycle Bin Forensics Analyzer...")
    print("=" * 50)
    
    analyzer = RecycleBinAnalyzer()
    
    print(f"Recycle Bin Path: {analyzer.recycle_bin_path}")
    print()
    
    # Test listing items
    print("1. Listing recycled items:")
    items = analyzer.list_recycled_items()
    print(json.dumps(items, indent=2, default=str))
    print()
    
    # Test timeline
    print("2. Generating timeline:")
    timeline = analyzer.generate_timeline()
    print(json.dumps(timeline, indent=2, default=str))
    print()
    
    # Test search (if items exist)
    if items and len(items) > 0 and 'error' not in items[0]:
        print("3. Testing search functionality:")
        search_results = analyzer.search_items(query="", file_type=".txt")
        print(f"Found {len(search_results)} .txt files")
        print()
        
        # Test item details
        if items[0].get('item_id'):
            print("4. Getting item details:")
            details = analyzer.get_item_details(items[0]['item_id'])
            print(json.dumps(details, indent=2, default=str))
    
    print("Test completed!")

if __name__ == "__main__":
    test_analyzer()