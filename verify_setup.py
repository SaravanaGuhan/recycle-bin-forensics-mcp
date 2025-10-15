#!/usr/bin/env python3
"""
Verify that the Recycle Bin Forensics MCP Server is ready to use
"""

import json
import sys
from pathlib import Path

def verify_setup():
    """Verify all components are ready"""
    print("VERIFYING RECYCLE BIN FORENSICS MCP SETUP")
    print("=" * 60)
    
    checks_passed = 0
    total_checks = 6
    
    # Check 1: Python dependencies
    print("\n1. Checking Python dependencies...")
    try:
        import mcp
        import struct
        import datetime
        print("   ✅ All required Python packages available")
        checks_passed += 1
    except ImportError as e:
        print(f"   ❌ Missing dependency: {e}")
        print("   Run: pip install -r requirements.txt")
    
    # Check 2: MCP server file
    print("\n2. Checking MCP server file...")
    server_file = Path(__file__).parent / "recycle_bin_server.py"
    if server_file.exists():
        print("   ✅ MCP server file found")
        checks_passed += 1
    else:
        print("   ❌ MCP server file missing")
    
    # Check 3: MCP configuration
    print("\n3. Checking MCP configuration...")
    config_file = Path(".kiro/settings/mcp.json")
    if config_file.exists():
        try:
            with open(config_file, 'r') as f:
                config = json.load(f)
            
            if "recycle-bin-forensics" in config.get("mcpServers", {}):
                print("   ✅ MCP configuration found")
                checks_passed += 1
            else:
                print("   ❌ MCP server not configured")
        except Exception as e:
            print(f"   ❌ Error reading MCP config: {e}")
    else:
        print("   ❌ MCP configuration file not found")
    
    # Check 4: Server functionality
    print("\n4. Testing server functionality...")
    try:
        sys.path.insert(0, str(Path(__file__).parent))
        from recycle_bin_server import RecycleBinAnalyzer
        
        analyzer = RecycleBinAnalyzer()
        items = analyzer.list_recycled_items()
        
        if items:
            valid_items = [i for i in items if 'error' not in i]
            print(f"   ✅ Server working - found {len(valid_items)} recycled items")
            checks_passed += 1
        else:
            print("   ⚠️  Server working but no items found (empty recycle bin)")
            checks_passed += 1
    except Exception as e:
        print(f"   ❌ Server test failed: {e}")
    
    # Check 5: Recycle Bin access
    print("\n5. Checking Recycle Bin access...")
    try:
        recycle_path = Path("C:\\$Recycle.Bin")
        if recycle_path.exists():
            print("   ✅ Recycle Bin path accessible")
            checks_passed += 1
        else:
            print("   ❌ Recycle Bin path not found")
    except Exception as e:
        print(f"   ❌ Recycle Bin access error: {e}")
    
    # Check 6: Test files
    print("\n6. Checking test files...")
    base_path = Path(__file__).parent
    test_files = ["test_server.py", "test_mcp_tools.py", "test_forensic_scenarios.py"]
    missing_tests = [f for f in test_files if not (base_path / f).exists()]
    
    if not missing_tests:
        print("   ✅ All test files present")
        checks_passed += 1
    else:
        print(f"   ❌ Missing test files: {missing_tests}")
    
    # Summary
    print("\n" + "=" * 60)
    print(f"SETUP VERIFICATION: {checks_passed}/{total_checks} checks passed")
    
    if checks_passed == total_checks:
        print("SETUP COMPLETE! Ready to use with Kiro.")
        print("\nNext steps:")
        print("1. Restart Kiro to load MCP configuration")
        print("2. Try: 'List all recycled items'")
        print("3. Try: 'Generate a forensic timeline'")
        return True
    else:
        print("Setup incomplete. Please fix the issues above.")
        return False

if __name__ == "__main__":
    verify_setup()