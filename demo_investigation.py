#!/usr/bin/env python3
"""
Demo forensic investigation to show what Kiro will see
"""

import json
import sys
from pathlib import Path
from datetime import datetime

# Add the current directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

from recycle_bin_server import RecycleBinAnalyzer

def demo_investigation():
    """Simulate what a user would see through Kiro"""
    print("🕵️ DEMO FORENSIC INVESTIGATION")
    print("This is what you'll see when using the MCP server through Kiro")
    print("=" * 70)
    
    analyzer = RecycleBinAnalyzer()
    
    # Demo 1: List all items
    print("\n💬 User: 'List all recycled items'")
    print("🤖 Kiro Response:")
    items = analyzer.list_recycled_items()
    valid_items = [i for i in items if 'error' not in i]
    
    print(f"I found {len(valid_items)} deleted files in your Recycle Bin:")
    for i, item in enumerate(valid_items, 1):
        filename = Path(item['original_path']).name
        size_mb = item['file_size'] / (1024 * 1024)
        deleted_date = datetime.fromisoformat(item['deletion_time']).strftime('%Y-%m-%d %H:%M')
        recoverable = "✅ Recoverable" if item['data_file_exists'] else "❌ Lost"
        
        print(f"{i}. **{filename}**")
        print(f"   • Size: {size_mb:.1f} MB")
        print(f"   • Deleted: {deleted_date}")
        print(f"   • Status: {recoverable}")
        print(f"   • Path: {item['original_path']}")
        print()
    
    # Demo 2: Timeline analysis
    print("\n💬 User: 'Generate a forensic timeline'")
    print("🤖 Kiro Response:")
    timeline = analyzer.generate_timeline()
    
    print("Here's the chronological timeline of file deletions:")
    for event in timeline:
        filename = Path(event['file_path']).name
        date = datetime.fromisoformat(event['timestamp']).strftime('%Y-%m-%d %H:%M:%S')
        size_mb = event['file_size'] / (1024 * 1024)
        print(f"📅 {date} - **{filename}** ({size_mb:.1f} MB)")
    
    # Demo 3: Search for documents
    print("\n💬 User: 'Search for document files in recycle bin'")
    print("🤖 Kiro Response:")
    doc_extensions = ['.docx', '.pdf', '.txt', '.md']
    doc_files = []
    
    for item in valid_items:
        ext = Path(item['original_path']).suffix.lower()
        if ext in doc_extensions:
            doc_files.append(item)
    
    if doc_files:
        print(f"I found {len(doc_files)} document files:")
        for doc in doc_files:
            filename = Path(doc['original_path']).name
            ext = Path(doc['original_path']).suffix.upper()
            print(f"📄 **{filename}** ({ext} file)")
    else:
        print("No document files found in the Recycle Bin.")
    
    # Demo 4: Large files
    print("\n💬 User: 'Show me large files over 10MB'")
    print("🤖 Kiro Response:")
    large_files = [item for item in valid_items if item['file_size'] > 10 * 1024 * 1024]
    
    if large_files:
        print(f"Found {len(large_files)} large files:")
        for file in large_files:
            filename = Path(file['original_path']).name
            size_mb = file['file_size'] / (1024 * 1024)
            print(f"📦 **{filename}** - {size_mb:.1f} MB")
    else:
        print("No files larger than 10MB found.")
    
    # Demo 5: Recovery assessment
    print("\n💬 User: 'What files can be recovered?'")
    print("🤖 Kiro Response:")
    recoverable = [item for item in valid_items if item['data_file_exists']]
    total_size = sum(item['file_size'] for item in recoverable) / (1024 * 1024)
    
    print(f"**Recovery Status:** {len(recoverable)} out of {len(valid_items)} files can be recovered")
    print(f"**Total Recoverable Data:** {total_size:.1f} MB")
    print(f"**Recovery Rate:** {len(recoverable)/len(valid_items)*100:.0f}%")
    
    if recoverable:
        print("\nRecoverable files:")
        for file in recoverable:
            filename = Path(file['original_path']).name
            print(f"✅ {filename}")
    
    print("\n" + "=" * 70)
    print("🎯 This is exactly what you'll see when using the MCP server!")
    print("Ready to try it with Kiro? Just restart Kiro and start asking questions!")

if __name__ == "__main__":
    demo_investigation()