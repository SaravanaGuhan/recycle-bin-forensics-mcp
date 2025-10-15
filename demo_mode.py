#!/usr/bin/env python3
"""
Demo mode for Recycle Bin Forensics MCP Server
Creates sample data for testing when actual Recycle Bin access is limited
"""

import json
import os
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

class DemoRecycleBinAnalyzer:
    """Demo version with sample data for testing"""
    
    def __init__(self):
        self.demo_data = self._create_demo_data()
    
    def _create_demo_data(self):
        """Create realistic demo data"""
        base_time = datetime.now() - timedelta(days=30)
        
        return [
            {
                'item_id': 'A1B2C3D4',
                'original_path': 'C:\\Users\\John\\Documents\\confidential_report.pdf',
                'file_size': 2048576,
                'deletion_time': (base_time + timedelta(days=1)).isoformat(),
                'data_file_exists': True,
                'version': 2,
                'can_recover': True
            },
            {
                'item_id': 'E5F6G7H8',
                'original_path': 'C:\\Users\\John\\Desktop\\financial_data.xlsx',
                'file_size': 1024000,
                'deletion_time': (base_time + timedelta(days=5)).isoformat(),
                'data_file_exists': True,
                'version': 2,
                'can_recover': True
            },
            {
                'item_id': 'I9J0K1L2',
                'original_path': 'C:\\Users\\John\\Pictures\\evidence_photo.jpg',
                'file_size': 5242880,
                'deletion_time': (base_time + timedelta(days=10)).isoformat(),
                'data_file_exists': False,
                'version': 2,
                'can_recover': False
            },
            {
                'item_id': 'M3N4O5P6',
                'original_path': 'C:\\Users\\John\\Downloads\\suspicious_file.exe',
                'file_size': 8388608,
                'deletion_time': (base_time + timedelta(days=15)).isoformat(),
                'data_file_exists': True,
                'version': 2,
                'can_recover': True
            },
            {
                'item_id': 'Q7R8S9T0',
                'original_path': 'C:\\Users\\John\\Documents\\meeting_notes.txt',
                'file_size': 4096,
                'deletion_time': (base_time + timedelta(days=20)).isoformat(),
                'data_file_exists': True,
                'version': 2,
                'can_recover': True
            }
        ]
    
    def list_recycled_items(self):
        """Return demo recycled items"""
        return self.demo_data
    
    def get_item_details(self, item_id: str):
        """Get details for a specific demo item"""
        for item in self.demo_data:
            if item['item_id'] == item_id:
                return {
                    **item,
                    'info_file_size': 544,
                    'data_file_size': item['file_size'],
                    'info_file': f'C:\\$Recycle.Bin\\Demo\\$I{item_id}',
                    'data_file_path': f'C:\\$Recycle.Bin\\Demo\\$R{item_id}' if item['data_file_exists'] else None
                }
        return {'error': f'Item {item_id} not found'}
    
    def search_items(self, query="", file_type="", date_from="", date_to=""):
        """Search demo items"""
        filtered_items = []
        
        for item in self.demo_data:
            # Filter by filename
            if query and query.lower() not in item['original_path'].lower():
                continue
            
            # Filter by file type
            if file_type:
                if not item['original_path'].lower().endswith(file_type.lower()):
                    continue
            
            # Filter by date range
            if date_from or date_to:
                try:
                    item_date = datetime.fromisoformat(item['deletion_time'])
                    if date_from and item_date < datetime.fromisoformat(date_from):
                        continue
                    if date_to and item_date > datetime.fromisoformat(date_to):
                        continue
                except:
                    continue
            
            filtered_items.append(item)
        
        return filtered_items
    
    def recover_item(self, item_id: str, destination: str = ""):
        """Simulate item recovery"""
        item = self.get_item_details(item_id)
        
        if 'error' in item:
            return item
        
        if not item['can_recover']:
            return {'error': 'Item data file no longer exists, cannot recover'}
        
        # Simulate recovery
        if destination:
            recovery_path = destination
        else:
            recovery_path = item['original_path']
        
        return {
            'success': True,
            'recovered_to': recovery_path,
            'original_path': item['original_path'],
            'file_size': item['file_size'],
            'note': 'DEMO MODE: Recovery simulated, no actual file operations performed'
        }
    
    def generate_timeline(self):
        """Generate demo timeline"""
        timeline = []
        
        for item in self.demo_data:
            timeline.append({
                'timestamp': item['deletion_time'],
                'action': 'deleted',
                'file_path': item['original_path'],
                'file_size': item['file_size'],
                'item_id': item['item_id']
            })
        
        # Sort by timestamp
        timeline.sort(key=lambda x: x['timestamp'])
        return timeline

def test_demo():
    """Test the demo analyzer"""
    print("Testing Demo Recycle Bin Analyzer...")
    print("=" * 50)
    
    analyzer = DemoRecycleBinAnalyzer()
    
    # Test all functions
    print("1. Demo recycled items:")
    items = analyzer.list_recycled_items()
    print(json.dumps(items[:2], indent=2, default=str))  # Show first 2 items
    print(f"... and {len(items)-2} more items")
    print()
    
    print("2. Item details:")
    details = analyzer.get_item_details('A1B2C3D4')
    print(json.dumps(details, indent=2, default=str))
    print()
    
    print("3. Search for PDF files:")
    pdf_files = analyzer.search_items(file_type='.pdf')
    print(f"Found {len(pdf_files)} PDF files")
    print()
    
    print("4. Recovery simulation:")
    recovery = analyzer.recover_item('A1B2C3D4')
    print(json.dumps(recovery, indent=2, default=str))
    print()
    
    print("5. Timeline:")
    timeline = analyzer.generate_timeline()
    print(f"Timeline has {len(timeline)} events")
    print(json.dumps(timeline[:2], indent=2, default=str))
    
    print("\nDemo test completed successfully!")

if __name__ == "__main__":
    test_demo()