# 📦 Installation Guide

## Method 1: Direct Clone (Recommended)

### Step 1: Clone Repository
```bash
git clone https://github.com/yourusername/recycle-bin-forensics-mcp.git
cd recycle-bin-forensics-mcp
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Verify Installation
```bash
python verify_setup.py
```

## Method 2: Package Installation

### Using pip (when published)
```bash
pip install recycle-bin-forensics-mcp
```

## MCP Configuration

### For Kiro IDE

1. **Locate your Kiro settings directory**
   - Windows: `%USERPROFILE%\.kiro\settings\`
   - Create if it doesn't exist

2. **Edit or create `mcp.json`**
```json
{
  "mcpServers": {
    "recycle-bin-forensics": {
      "command": "python",
      "args": ["C:\\path\\to\\recycle-bin-forensics-mcp\\recycle_bin_server.py"],
      "env": {
        "PYTHONPATH": "C:\\path\\to\\recycle-bin-forensics-mcp"
      },
      "disabled": false,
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
```

3. **Restart Kiro IDE**

### For Claude Desktop

1. **Locate Claude Desktop config**
   - Windows: `%APPDATA%\Claude\claude_desktop_config.json`
   - macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`

2. **Add MCP server configuration**
```json
{
  "mcpServers": {
    "recycle-bin-forensics": {
      "command": "python",
      "args": ["C:\\path\\to\\recycle-bin-forensics-mcp\\recycle_bin_server.py"]
    }
  }
}
```

3. **Restart Claude Desktop**

## Automated Setup

Use the included setup script:
```bash
python setup_mcp.py
```

This will:
- Detect your MCP configuration location
- Add the server configuration
- Verify the setup
- Provide next steps

## Verification

After installation, verify everything works:

```bash
# Test core functionality
python test_server.py

# Test MCP integration
python test_mcp_simple.py

# Full verification
python verify_setup.py
```

## Troubleshooting

### Common Issues

1. **"Module not found" error**
   ```bash
   pip install -r requirements.txt
   ```

2. **"Permission denied" accessing Recycle Bin**
   - Run as administrator (optional)
   - Tool works with accessible folders

3. **MCP server not loading**
   - Check file paths in configuration
   - Verify Python path is correct
   - Restart your MCP client

### Getting Help

- Check [GitHub Issues](https://github.com/yourusername/recycle-bin-forensics-mcp/issues)
- Run `python verify_setup.py` for diagnostic information
- Review logs in your MCP client