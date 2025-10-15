#!/usr/bin/env python3
"""
Setup script to configure the Recycle Bin Forensics MCP server
"""

import json
import os
from pathlib import Path

def setup_mcp_config():
    """Setup MCP configuration for the Recycle Bin Forensics server"""
    
    # Get current directory
    current_dir = Path(__file__).parent.absolute()
    server_path = current_dir / "recycle_bin_server.py"
    
    # MCP configuration
    mcp_config = {
        "mcpServers": {
            "recycle-bin-forensics": {
                "command": "python",
                "args": [str(server_path)],
                "env": {
                    "PYTHONPATH": str(current_dir)
                },
                "disabled": False,
                "autoApprove": [
                    "list_recycled_items",
                    "get_item_details",
                    "search_recycled_files",
                    "analyze_timeline",
                    "export_forensic_report"
                ]
            }
        }
    }
    
    print("MCP Configuration for Recycle Bin Forensics:")
    print("=" * 50)
    print(json.dumps(mcp_config, indent=2))
    print()
    
    # Check if .kiro directory exists
    kiro_dir = Path(".kiro/settings")
    if kiro_dir.exists():
        config_file = kiro_dir / "mcp.json"
        
        # Load existing config or create new
        if config_file.exists():
            with open(config_file, 'r') as f:
                existing_config = json.load(f)
            
            # Merge configurations
            if "mcpServers" not in existing_config:
                existing_config["mcpServers"] = {}
            
            existing_config["mcpServers"]["recycle-bin-forensics"] = mcp_config["mcpServers"]["recycle-bin-forensics"]
            
            with open(config_file, 'w') as f:
                json.dump(existing_config, f, indent=2)
            
            print(f"✅ Updated existing MCP config at: {config_file}")
        else:
            with open(config_file, 'w') as f:
                json.dump(mcp_config, f, indent=2)
            
            print(f"✅ Created new MCP config at: {config_file}")
    else:
        print("⚠️  .kiro/settings directory not found.")
        print("Please manually add the above configuration to your MCP settings.")
    
    print()
    print("Setup Instructions:")
    print("1. Make sure you have the required dependencies installed:")
    print("   pip install -r requirements.txt")
    print()
    print("2. Test the server locally:")
    print("   python test_server.py")
    print()
    print("3. Restart Kiro or reconnect MCP servers to load the new configuration")
    print()
    print("4. Available tools:")
    print("   - list_recycled_items")
    print("   - get_item_details")
    print("   - search_recycled_files")
    print("   - recover_item")
    print("   - analyze_timeline")
    print("   - export_forensic_report")

if __name__ == "__main__":
    setup_mcp_config()