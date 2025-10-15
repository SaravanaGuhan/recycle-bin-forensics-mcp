# 🚀 Quick Start Guide - Recycle Bin Forensics MCP

## How to Add & Test the MCP Server

### Step 1: Restart Kiro
1. **Close Kiro completely**
2. **Restart Kiro** to load the new MCP configuration
3. The server should automatically connect

### Step 2: Verify MCP Connection
Look for the MCP server in Kiro's interface:
- Check the **MCP Server view** in the Kiro feature panel
- You should see "recycle-bin-forensics" listed as connected

### Step 3: Start Testing with Natural Language

Try these commands in Kiro chat:

#### Basic Commands
```
List all recycled items
```

```
Show me what's in the recycle bin
```

#### Search Commands
```
Search for PDF files in the recycle bin
```

```
Find files deleted in the last 30 days
```

```
Search for files containing "security" in the name
```

#### Analysis Commands
```
Generate a forensic timeline of deletions
```

```
Analyze the recycle bin contents
```

```
Show me the largest files in recycle bin
```

#### Detailed Investigation
```
Get details for item HLCQJ6.docx
```

```
Export a forensic report in JSON format
```

```
Show me files that can be recovered
```

### Step 4: Advanced Forensic Queries

```
What sensitive files were deleted recently?
```

```
Create a timeline of all file deletions
```

```
Which files are over 1MB and can be recovered?
```

```
Generate a comprehensive forensic report
```

### Step 5: File Recovery (Simulation)
```
Recover the file with ID HLCQJ6.docx to C:\Temp\recovered.docx
```

## 🔧 Troubleshooting

### If MCP Server Doesn't Connect:

1. **Check Python Path**
   ```bash
   cd recycle-bin-forensics-mcp
   python recycle_bin_server.py
   ```

2. **Verify Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Test Manually**
   ```bash
   python test_server.py
   ```

4. **Check MCP Configuration**
   - Open Command Palette in Kiro
   - Search for "MCP"
   - Check server status

### If You Get Permission Errors:
- Run Kiro as Administrator (for full Recycle Bin access)
- Or use the demo mode for testing

## 📊 Expected Results

When working correctly, you should see:
- **6 deleted files** found on your system
- **Complete file paths** and metadata
- **Deletion timestamps** 
- **Recovery status** for each file
- **Professional forensic reports**

## 🎯 Test Scenarios

### Scenario 1: Basic Investigation
1. "List all recycled items"
2. "Show me the deletion timeline"
3. "Which files can be recovered?"

### Scenario 2: Targeted Search
1. "Search for document files"
2. "Find files deleted this month"
3. "Show me large files over 1MB"

### Scenario 3: Forensic Analysis
1. "Generate a forensic timeline"
2. "Export a comprehensive report"
3. "Analyze file types in recycle bin"

## ✅ Success Indicators

You'll know it's working when:
- ✅ MCP server shows as "Connected" in Kiro
- ✅ Natural language queries return forensic data
- ✅ You see real file paths and timestamps
- ✅ Reports generate with actual system data
- ✅ All 6 forensic tools respond correctly

## 🆘 Need Help?

If something isn't working:
1. Check the console for error messages
2. Run the test scripts to verify functionality
3. Ensure Python dependencies are installed
4. Try restarting Kiro completely

The server is ready and all tests pass - you should be able to start forensic investigations immediately!