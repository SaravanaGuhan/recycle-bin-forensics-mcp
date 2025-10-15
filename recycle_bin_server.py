#!/usr/bin/env python3
"""
Recycle Bin Forensics MCP Server
Provides forensic analysis tools for Windows Recycle Bin
"""

import asyncio
import json
import os
import struct
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from mcp.server import Server
from mcp.server.models import InitializationOptions
from mcp.server.stdio import stdio_server
from mcp.types import (
    Tool,
    TextContent
)

# Initialize the MCP server
server = Server("recycle-bin-forensics")

class RecycleBinAnalyzer:
    """Handles Windows Recycle Bin forensic analysis"""
    
    def __init__(self):
        self.recycle_bin_path = self._get_recycle_bin_path()
    
    def _get_recycle_bin_path(self) -> Path:
        """Get the path to the current user's Recycle Bin"""
        import getpass
        
        # Try to get current user's SID
        try:
            import win32security
            user_sid = win32security.GetUserName()
            # Convert username to SID if possible
        except:
            user_sid = None
        
        # For current user, try multiple approaches
        drives = ['C:', 'D:', 'E:', 'F:']  # Common drive letters
        
        for drive in drives:
            recycle_path = Path(f"{drive}\\$Recycle.Bin")
            if recycle_path.exists():
                try:
                    # Find accessible user folders
                    for sid_folder in recycle_path.iterdir():
                        if sid_folder.is_dir() and not sid_folder.name.startswith('.'):
                            # Test if we can access this folder
                            try:
                                list(sid_folder.iterdir())
                                return sid_folder
                            except PermissionError:
                                continue
                except PermissionError:
                    continue
        
        # Fallback: try user's profile recycle bin
        user_profile = Path.home()
        possible_paths = [
            user_profile / "AppData" / "Local" / "Temp" / "$Recycle.Bin",
            Path("C:\\Users") / getpass.getuser() / "Desktop" / "$Recycle.Bin"
        ]
        
        for path in possible_paths:
            if path.exists():
                return path
        
        return Path("C:\\$Recycle.Bin")
    
    def _parse_info_file(self, info_file_path: Path) -> Dict[str, Any]:
        """Parse $I info file to extract metadata"""
        try:
            with open(info_file_path, 'rb') as f:
                data = f.read()
            
            # Parse the $I file structure
            if len(data) < 24:
                return {}
            
            # Read header (version, file size, deletion time)
            version = struct.unpack('<Q', data[0:8])[0]
            file_size = struct.unpack('<Q', data[8:16])[0]
            deletion_time = struct.unpack('<Q', data[16:24])[0]
            
            # Convert Windows FILETIME to datetime
            # FILETIME is 100-nanosecond intervals since Jan 1, 1601
            if deletion_time > 0:
                deletion_datetime = datetime.fromtimestamp((deletion_time - 116444736000000000) / 10000000)
            else:
                deletion_datetime = None
            
            # Extract original path (Unicode string after header)
            original_path = ""
            if len(data) > 28:  # Need at least 4 bytes for path length
                try:
                    path_data = data[24:]
                    
                    # First 4 bytes are the path length 
                    path_length = struct.unpack('<L', path_data[0:4])[0]
                    
                    # Skip the length field and decode all available path data
                    actual_path_data = path_data[4:]
                    
                    # Decode as UTF-16LE and remove null terminators
                    original_path = actual_path_data.decode('utf-16le', errors='ignore').rstrip('\x00')
                    
                except Exception as e:
                    original_path = f"[Path decode error: {str(e)}]"
            
            return {
                'version': version,
                'file_size': file_size,
                'deletion_time': deletion_datetime.isoformat() if deletion_datetime else None,
                'original_path': original_path,
                'info_file': str(info_file_path)
            }
        except Exception as e:
            return {'error': str(e)}
    
    def list_recycled_items(self) -> List[Dict[str, Any]]:
        """List all items in the Recycle Bin"""
        items = []
        
        if not self.recycle_bin_path.exists():
            return [{'error': 'Recycle Bin path not found'}]
        
        try:
            for item in self.recycle_bin_path.iterdir():
                if item.name.startswith('$I'):
                    # This is an info file
                    item_id = item.name[2:]  # Remove $I prefix
                    data_file = self.recycle_bin_path / f"$R{item_id}"
                    
                    metadata = self._parse_info_file(item)
                    metadata.update({
                        'item_id': item_id,
                        'data_file_exists': data_file.exists(),
                        'data_file_path': str(data_file) if data_file.exists() else None
                    })
                    
                    items.append(metadata)
        except Exception as e:
            return [{'error': f'Failed to list items: {str(e)}'}]
        
        return items
    
    def get_item_details(self, item_id: str) -> Dict[str, Any]:
        """Get detailed information about a specific recycled item"""
        info_file = self.recycle_bin_path / f"$I{item_id}"
        data_file = self.recycle_bin_path / f"$R{item_id}"
        
        if not info_file.exists():
            return {'error': f'Item {item_id} not found'}
        
        details = self._parse_info_file(info_file)
        details.update({
            'item_id': item_id,
            'data_file_exists': data_file.exists(),
            'data_file_size': data_file.stat().st_size if data_file.exists() else 0,
            'info_file_size': info_file.stat().st_size,
            'can_recover': data_file.exists()
        })
        
        return details
    
    def search_items(self, query: str = "", file_type: str = "", date_from: str = "", date_to: str = "") -> List[Dict[str, Any]]:
        """Search recycled items by various criteria"""
        all_items = self.list_recycled_items()
        filtered_items = []
        
        for item in all_items:
            if 'error' in item:
                continue
            
            # Filter by filename
            if query and query.lower() not in item.get('original_path', '').lower():
                continue
            
            # Filter by file type
            if file_type:
                original_path = item.get('original_path', '')
                if not original_path.lower().endswith(file_type.lower()):
                    continue
            
            # Filter by date range
            if date_from or date_to:
                deletion_time = item.get('deletion_time')
                if deletion_time:
                    try:
                        item_date = datetime.fromisoformat(deletion_time)
                        if date_from and item_date < datetime.fromisoformat(date_from):
                            continue
                        if date_to and item_date > datetime.fromisoformat(date_to):
                            continue
                    except:
                        continue
            
            filtered_items.append(item)
        
        return filtered_items
    
    def recover_item(self, item_id: str, destination: str = "") -> Dict[str, Any]:
        """Recover an item from the Recycle Bin"""
        data_file = self.recycle_bin_path / f"$R{item_id}"
        info_file = self.recycle_bin_path / f"$I{item_id}"
        
        if not data_file.exists() or not info_file.exists():
            return {'error': f'Item {item_id} not found or incomplete'}
        
        # Get original path
        metadata = self._parse_info_file(info_file)
        original_path = metadata.get('original_path', '')
        
        if not original_path:
            return {'error': 'Could not determine original path'}
        
        # Determine recovery destination
        if destination:
            recovery_path = Path(destination)
        else:
            recovery_path = Path(original_path)
        
        try:
            # Create directory if needed
            recovery_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Copy the file
            import shutil
            shutil.copy2(data_file, recovery_path)
            
            return {
                'success': True,
                'recovered_to': str(recovery_path),
                'original_path': original_path,
                'file_size': recovery_path.stat().st_size
            }
        except Exception as e:
            return {'error': f'Recovery failed: {str(e)}'}
    
    def generate_timeline(self) -> List[Dict[str, Any]]:
        """Generate a timeline of deletions"""
        items = self.list_recycled_items()
        timeline = []
        
        for item in items:
            if 'error' in item or not item.get('deletion_time'):
                continue
            
            timeline.append({
                'timestamp': item['deletion_time'],
                'action': 'deleted',
                'file_path': item.get('original_path', 'Unknown'),
                'file_size': item.get('file_size', 0),
                'item_id': item.get('item_id', '')
            })
        
        # Sort by timestamp
        timeline.sort(key=lambda x: x['timestamp'])
        return timeline

# Initialize analyzer
analyzer = RecycleBinAnalyzer()

@server.list_tools()
async def handle_list_tools() -> List[Tool]:
    """List available tools"""
    return [
        Tool(
            name="list_recycled_items",
            description="List all items currently in the Recycle Bin with metadata",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="get_item_details",
            description="Get detailed information about a specific recycled item",
            inputSchema={
                "type": "object",
                "properties": {
                    "item_id": {
                        "type": "string",
                        "description": "The ID of the recycled item"
                    }
                },
                "required": ["item_id"]
            }
        ),
        Tool(
            name="search_recycled_files",
            description="Search recycled files by name, type, or date range",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Search query for filename"
                    },
                    "file_type": {
                        "type": "string",
                        "description": "File extension to filter by (e.g., '.txt', '.jpg')"
                    },
                    "date_from": {
                        "type": "string",
                        "description": "Start date in ISO format (YYYY-MM-DD)"
                    },
                    "date_to": {
                        "type": "string",
                        "description": "End date in ISO format (YYYY-MM-DD)"
                    }
                },
                "required": []
            }
        ),
        Tool(
            name="recover_item",
            description="Recover a specific item from the Recycle Bin",
            inputSchema={
                "type": "object",
                "properties": {
                    "item_id": {
                        "type": "string",
                        "description": "The ID of the item to recover"
                    },
                    "destination": {
                        "type": "string",
                        "description": "Optional custom recovery path"
                    }
                },
                "required": ["item_id"]
            }
        ),
        Tool(
            name="analyze_timeline",
            description="Generate a timeline of file deletions",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="export_forensic_report",
            description="Export a comprehensive forensic report of Recycle Bin contents",
            inputSchema={
                "type": "object",
                "properties": {
                    "format": {
                        "type": "string",
                        "description": "Report format: 'json' or 'csv'",
                        "enum": ["json", "csv"]
                    }
                },
                "required": []
            }
        )
    ]

@server.call_tool()
async def handle_call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
    """Handle tool calls"""
    
    if name == "list_recycled_items":
        items = analyzer.list_recycled_items()
        return [TextContent(
            type="text",
            text=json.dumps(items, indent=2, default=str)
        )]
    
    elif name == "get_item_details":
        item_id = arguments.get("item_id", "")
        details = analyzer.get_item_details(item_id)
        return [TextContent(
            type="text",
            text=json.dumps(details, indent=2, default=str)
        )]
    
    elif name == "search_recycled_files":
        query = arguments.get("query", "")
        file_type = arguments.get("file_type", "")
        date_from = arguments.get("date_from", "")
        date_to = arguments.get("date_to", "")
        
        results = analyzer.search_items(query, file_type, date_from, date_to)
        return [TextContent(
            type="text",
            text=json.dumps(results, indent=2, default=str)
        )]
    
    elif name == "recover_item":
        item_id = arguments.get("item_id", "")
        destination = arguments.get("destination", "")
        
        result = analyzer.recover_item(item_id, destination)
        return [TextContent(
            type="text",
            text=json.dumps(result, indent=2, default=str)
        )]
    
    elif name == "analyze_timeline":
        timeline = analyzer.generate_timeline()
        return [TextContent(
            type="text",
            text=json.dumps(timeline, indent=2, default=str)
        )]
    
    elif name == "export_forensic_report":
        format_type = arguments.get("format", "json")
        items = analyzer.list_recycled_items()
        timeline = analyzer.generate_timeline()
        
        report = {
            "report_generated": datetime.now().isoformat(),
            "total_items": len([i for i in items if 'error' not in i]),
            "recycle_bin_path": str(analyzer.recycle_bin_path),
            "items": items,
            "timeline": timeline
        }
        
        if format_type == "csv":
            # Convert to CSV format
            csv_lines = ["timestamp,action,file_path,file_size,item_id"]
            for event in timeline:
                csv_lines.append(f"{event['timestamp']},{event['action']},{event['file_path']},{event['file_size']},{event['item_id']}")
            
            return [TextContent(
                type="text",
                text="\n".join(csv_lines)
            )]
        else:
            return [TextContent(
                type="text",
                text=json.dumps(report, indent=2, default=str)
            )]
    
    else:
        return [TextContent(
            type="text",
            text=f"Unknown tool: {name}"
        )]

async def main():
    # Run the server using stdin/stdout streams
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="recycle-bin-forensics",
                server_version="1.0.0",
                capabilities=server.get_capabilities(
                    notification_options=None,
                    experimental_capabilities=None,
                )
            )
        )

if __name__ == "__main__":
    asyncio.run(main())