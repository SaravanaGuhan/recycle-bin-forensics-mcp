#!/usr/bin/env python3
"""
Simple test for MCP server functionality
"""

import asyncio
import json
import sys
from pathlib import Path

# Add the current directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

from recycle_bin_server import server, analyzer

async def test_mcp_tools():
    """Test MCP tools directly"""
    print("Testing MCP Tools...")
    print("=" * 40)
    
    # Test analyzer directly
    print("1. Testing analyzer functionality...")
    items = analyzer.list_recycled_items()
    print(f"Found {len(items)} recycled items")
    if items and 'error' not in items[0]:
        print(f"First item: {items[0].get('original_path', 'Unknown')}")
    print()
    
    # Test timeline
    print("2. Testing timeline...")
    timeline = analyzer.generate_timeline()
    print(f"Timeline has {len(timeline)} events")
    if timeline:
        print(f"Latest deletion: {timeline[-1].get('timestamp', 'Unknown')}")
    print()
    
    # Test search
    print("3. Testing search...")
    search_results = analyzer.search_items(query="", file_type=".docx")
    print(f"Found {len(search_results)} .docx files")
    print()
    
    print("✅ MCP tools test completed successfully!")

if __name__ == "__main__":
    asyncio.run(test_mcp_tools())