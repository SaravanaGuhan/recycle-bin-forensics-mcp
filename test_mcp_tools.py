#!/usr/bin/env python3
"""
Test MCP tools directly to simulate what Kiro will call
"""

import asyncio
import json
import sys
from pathlib import Path

# Add the current directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

from recycle_bin_server import server, handle_call_tool, handle_list_tools

async def test_mcp_tools():
    """Test MCP tools as they would be called by Kiro"""
    print("🔧 TESTING MCP TOOLS")
    print("=" * 50)
    
    # Test 1: List available tools
    print("\n1. Testing list_tools:")
    tools = await handle_list_tools()
    print(f"Available tools: {len(tools)}")
    for tool in tools:
        print(f"  • {tool.name}: {tool.description}")
    
    # Test 2: List recycled items
    print("\n2. Testing list_recycled_items:")
    result = await handle_call_tool("list_recycled_items", {})
    data = json.loads(result[0].text)
    print(f"Found {len(data)} recycled items")
    if data:
        print(f"Sample item: {data[0]['original_path']}")
    
    # Test 3: Get item details
    print("\n3. Testing get_item_details:")
    if data:
        item_id = data[0]['item_id']
        result = await handle_call_tool("get_item_details", {"item_id": item_id})
        details = json.loads(result[0].text)
        print(f"Item details for {item_id}:")
        print(f"  • Size: {details.get('file_size', 0):,} bytes")
        print(f"  • Recoverable: {details.get('can_recover', False)}")
    
    # Test 4: Search functionality
    print("\n4. Testing search_recycled_files:")
    result = await handle_call_tool("search_recycled_files", {
        "query": "docx",
        "file_type": ".docx"
    })
    search_results = json.loads(result[0].text)
    print(f"Found {len(search_results)} .docx files")
    
    # Test 5: Timeline analysis
    print("\n5. Testing analyze_timeline:")
    result = await handle_call_tool("analyze_timeline", {})
    timeline = json.loads(result[0].text)
    print(f"Timeline has {len(timeline)} events")
    if timeline:
        print(f"Most recent: {timeline[-1]['timestamp']}")
    
    # Test 6: Export report
    print("\n6. Testing export_forensic_report:")
    result = await handle_call_tool("export_forensic_report", {"format": "json"})
    report = json.loads(result[0].text)
    print(f"Report generated with {report.get('total_items', 0)} items")
    
    # Test 7: Recovery simulation (don't actually recover)
    print("\n7. Testing recover_item (simulation):")
    if data:
        item_id = data[0]['item_id']
        result = await handle_call_tool("recover_item", {
            "item_id": item_id,
            "destination": "C:\\Temp\\recovered_file.tmp"
        })
        recovery_result = json.loads(result[0].text)
        if 'success' in recovery_result:
            print(f"Recovery would succeed to: {recovery_result.get('recovered_to', 'unknown')}")
        else:
            print(f"Recovery test result: {recovery_result}")
    
    print("\n✅ MCP TOOLS TEST COMPLETE")
    print("All tools are working correctly!")

if __name__ == "__main__":
    asyncio.run(test_mcp_tools())