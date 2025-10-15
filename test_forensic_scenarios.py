#!/usr/bin/env python3
"""
Test specific forensic scenarios with the Recycle Bin MCP Server
"""

import json
import sys
from pathlib import Path

# Add the current directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

from recycle_bin_server import RecycleBinAnalyzer

def test_forensic_scenarios():
    """Test various forensic investigation scenarios"""
    print("🔍 FORENSIC INVESTIGATION TEST SCENARIOS")
    print("=" * 60)
    
    analyzer = RecycleBinAnalyzer()
    
    # Scenario 1: Timeline Analysis
    print("\n📅 SCENARIO 1: Timeline Analysis")
    print("-" * 40)
    timeline = analyzer.generate_timeline()
    
    print(f"Found {len(timeline)} deletion events")
    print("Recent deletions (last 30 days):")
    
    from datetime import datetime, timedelta
    recent_cutoff = datetime.now() - timedelta(days=30)
    
    recent_deletions = [
        event for event in timeline 
        if datetime.fromisoformat(event['timestamp']) > recent_cutoff
    ]
    
    for event in recent_deletions[-3:]:  # Show last 3
        print(f"  • {event['timestamp']}: {Path(event['file_path']).name} ({event['file_size']:,} bytes)")
    
    # Scenario 2: Search for Sensitive Files
    print("\n🔒 SCENARIO 2: Search for Sensitive Files")
    print("-" * 40)
    
    sensitive_keywords = ['password', 'confidential', 'secret', 'private', 'security']
    all_items = analyzer.list_recycled_items()
    
    sensitive_files = []
    for item in all_items:
        if 'error' not in item:
            path = item.get('original_path', '').lower()
            for keyword in sensitive_keywords:
                if keyword in path:
                    sensitive_files.append(item)
                    break
    
    print(f"Found {len(sensitive_files)} potentially sensitive files:")
    for item in sensitive_files:
        print(f"  • {Path(item['original_path']).name}")
        print(f"    Path: {item['original_path']}")
        print(f"    Deleted: {item['deletion_time']}")
        print()
    
    # Scenario 3: Large File Analysis
    print("\n📊 SCENARIO 3: Large File Analysis")
    print("-" * 40)
    
    large_files = [
        item for item in all_items 
        if 'error' not in item and item.get('file_size', 0) > 1000000  # > 1MB
    ]
    
    large_files.sort(key=lambda x: x['file_size'], reverse=True)
    
    print(f"Found {len(large_files)} large files (>1MB):")
    for item in large_files[:5]:  # Top 5
        size_mb = item['file_size'] / (1024 * 1024)
        print(f"  • {Path(item['original_path']).name}: {size_mb:.1f} MB")
        print(f"    Recoverable: {'Yes' if item['data_file_exists'] else 'No'}")
    
    # Scenario 4: File Type Analysis
    print("\n📁 SCENARIO 4: File Type Analysis")
    print("-" * 40)
    
    file_types = {}
    for item in all_items:
        if 'error' not in item:
            ext = Path(item['original_path']).suffix.lower()
            if ext:
                file_types[ext] = file_types.get(ext, 0) + 1
    
    print("File types found:")
    for ext, count in sorted(file_types.items(), key=lambda x: x[1], reverse=True):
        print(f"  • {ext}: {count} files")
    
    # Scenario 5: Recovery Assessment
    print("\n🔧 SCENARIO 5: Recovery Assessment")
    print("-" * 40)
    
    recoverable = [item for item in all_items if 'error' not in item and item.get('data_file_exists', False)]
    non_recoverable = [item for item in all_items if 'error' not in item and not item.get('data_file_exists', False)]
    
    total_recoverable_size = sum(item['file_size'] for item in recoverable)
    total_lost_size = sum(item['file_size'] for item in non_recoverable)
    
    print(f"Recovery Status:")
    print(f"  • Recoverable: {len(recoverable)} files ({total_recoverable_size / (1024*1024):.1f} MB)")
    print(f"  • Lost: {len(non_recoverable)} files ({total_lost_size / (1024*1024):.1f} MB)")
    print(f"  • Recovery Rate: {len(recoverable)/(len(recoverable)+len(non_recoverable))*100:.1f}%")
    
    # Scenario 6: Generate Forensic Report
    print("\n📋 SCENARIO 6: Forensic Report Generation")
    print("-" * 40)
    
    report = {
        "investigation_timestamp": datetime.now().isoformat(),
        "total_items_found": len(all_items),
        "timeline_events": len(timeline),
        "sensitive_files": len(sensitive_files),
        "large_files": len(large_files),
        "file_types": file_types,
        "recovery_stats": {
            "recoverable_files": len(recoverable),
            "lost_files": len(non_recoverable),
            "recovery_rate_percent": round(len(recoverable)/(len(recoverable)+len(non_recoverable))*100, 1)
        },
        "recent_activity": len(recent_deletions)
    }
    
    print("Forensic Summary Report:")
    print(json.dumps(report, indent=2))
    
    print("\n✅ FORENSIC INVESTIGATION COMPLETE")
    print("=" * 60)

if __name__ == "__main__":
    test_forensic_scenarios()