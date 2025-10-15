#!/usr/bin/env python3
"""
Deployment preparation script for Recycle Bin Forensics MCP
"""

import json
import os
import subprocess
import sys
from pathlib import Path

def run_command(cmd, description):
    """Run a command and return success status"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {description} completed")
            return True
        else:
            print(f"❌ {description} failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ {description} failed: {str(e)}")
        return False

def check_git_status():
    """Check if we're in a git repository"""
    return Path('.git').exists()

def prepare_for_deployment():
    """Prepare the project for GitHub deployment"""
    print("🚀 PREPARING RECYCLE BIN FORENSICS MCP FOR DEPLOYMENT")
    print("=" * 60)
    
    # Check current directory
    if not Path('recycle_bin_server.py').exists():
        print("❌ Please run this script from the recycle-bin-forensics-mcp directory")
        return False
    
    success_count = 0
    total_checks = 8
    
    # 1. Run tests
    if run_command("python test_server.py", "Running core functionality tests"):
        success_count += 1
    
    # 2. Run verification
    if run_command("python verify_setup.py", "Running setup verification"):
        success_count += 1
    
    # 3. Check requirements
    if Path('requirements.txt').exists():
        print("✅ Requirements file exists")
        success_count += 1
    else:
        print("❌ Requirements file missing")
    
    # 4. Check README
    if Path('README.md').exists():
        print("✅ README file exists")
        success_count += 1
    else:
        print("❌ README file missing")
    
    # 5. Check LICENSE
    if Path('LICENSE').exists():
        print("✅ LICENSE file exists")
        success_count += 1
    else:
        print("❌ LICENSE file missing")
    
    # 6. Check .gitignore
    if Path('.gitignore').exists():
        print("✅ .gitignore file exists")
        success_count += 1
    else:
        print("❌ .gitignore file missing")
    
    # 7. Check GitHub workflows
    if Path('.github/workflows/test.yml').exists():
        print("✅ GitHub Actions workflow exists")
        success_count += 1
    else:
        print("❌ GitHub Actions workflow missing")
    
    # 8. Check if git is initialized
    if check_git_status():
        print("✅ Git repository initialized")
        success_count += 1
    else:
        print("⚠️  Git repository not initialized")
        init_git = input("Initialize git repository? (y/n): ").lower().strip()
        if init_git == 'y':
            if run_command("git init", "Initializing git repository"):
                success_count += 1
    
    print("\n" + "=" * 60)
    print(f"DEPLOYMENT READINESS: {success_count}/{total_checks} checks passed")
    
    if success_count >= 7:
        print("🎉 PROJECT IS READY FOR GITHUB DEPLOYMENT!")
        print("\nNext steps:")
        print("1. Create a new repository on GitHub")
        print("2. Add your files to git:")
        print("   git add .")
        print("   git commit -m 'Initial commit: Recycle Bin Forensics MCP Server'")
        print("3. Connect to GitHub:")
        print("   git remote add origin https://github.com/yourusername/recycle-bin-forensics-mcp.git")
        print("   git branch -M main")
        print("   git push -u origin main")
        print("\n4. Update README.md with your actual GitHub username")
        print("5. Create a release tag for version 1.0.0")
        
        # Generate sample MCP configuration for users
        sample_config = {
            "mcpServers": {
                "recycle-bin-forensics": {
                    "command": "python",
                    "args": ["path/to/recycle_bin_server.py"],
                    "env": {
                        "PYTHONPATH": "path/to/recycle-bin-forensics-mcp"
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
        
        with open('sample_mcp_config.json', 'w') as f:
            json.dump(sample_config, f, indent=2)
        
        print("\n📄 Created sample_mcp_config.json for users")
        return True
    else:
        print("⚠️  Please fix the issues above before deploying")
        return False

if __name__ == "__main__":
    prepare_for_deployment()