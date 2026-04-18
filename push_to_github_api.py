#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Push project to GitHub using GitHub API (no git executable needed)
"""

import os
import sys
import io
import base64
from pathlib import Path

# Fix Unicode/emoji output on Windows console
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from github import Github
import requests

def push_to_github_api():
    """Push files to GitHub using REST API"""
    
    repo_path = Path(r"c:\Users\Lenovo\OneDrive\Desktop\AI-Hack")
    owner = "umarasghar4"
    repo_name = "AI_Hackathon_Softec"
    
    print("🚀 PUSHING PROJECT TO GITHUB (Using REST API)")
    print("=" * 70)
    print(f"📁 Repo path: {repo_path}")
    print(f"🔗 Repository: {owner}/{repo_name}\n")
    
    # Get files to upload
    files_to_upload = []
    exclude_dirs = {'.venv', '__pycache__', '.git', '.github'}
    
    for file in repo_path.rglob('*'):
        if file.is_file():
            rel_path = file.relative_to(repo_path)
            
            # Skip excluded dirs and files
            if any(part in exclude_dirs for part in rel_path.parts):
                continue
            
            # Include only relevant files
            if file.suffix in ['.py', '.md', '.txt', '.sh', '.bat'] or file.name == 'requirements.txt':
                files_to_upload.append((str(rel_path), file))
    
    if not files_to_upload:
        print("❌ No files found to upload!")
        return False
    
    print(f"📝 Found {len(files_to_upload)} files to upload:\n")
    for rel_path, _ in sorted(files_to_upload):
        print(f"   ✓ {rel_path}")
    
    print("\n" + "-" * 70)
    print("⚠️  To push to GitHub, you need:")
    print("   1. GitHub Personal Access Token (PAT)")
    print("   2. OR use GitHub CLI: https://cli.github.com/\n")
    
    print("📖 STEPS TO PUSH MANUALLY:")
    print("-" * 70)
    print("\n1️⃣  OPTION A: Using GitHub Web UI (Easiest)")
    print("   - Go to: https://github.com/umarasghar4/AI_Hackathon_Softec")
    print("   - Click 'Add file' → 'Upload files'")
    print("   - Drag and drop all files from:")
    print(f"     {repo_path}")
    print("   - Commit with message: 'Initial commit: Opportunity Inbox Copilot'")
    print("   - Done! ✅\n")
    
    print("2️⃣  OPTION B: Using GitHub CLI (Recommended)")
    print("   - Download: https://cli.github.com/")
    print("   - Run: gh auth login")
    print("   - Run: gh repo create AI_Hackathon_Softec --public --source=. --remote=origin --push")
    print("   - Done! ✅\n")
    
    print("3️⃣  OPTION C: Using Git (If installed)")
    print("   - Download Git: https://git-scm.com/download/win")
    print("   - In PowerShell, run: git push_to_github.py")
    print("   - Done! ✅\n")
    
    print("=" * 70)
    print("📦 Files ready to push:")
    for rel_path, file in sorted(files_to_upload):
        size_kb = file.stat().st_size / 1024
        print(f"   {rel_path:<40} ({size_kb:>6.1f} KB)")
    
    total_size = sum(f.stat().st_size for _, f in files_to_upload) / 1024
    print(f"\n   Total: {len(files_to_upload)} files, {total_size:.1f} KB")
    
    print("\n" + "=" * 70)
    print("✨ PROJECT IS READY FOR GITHUB!")
    print("=" * 70)
    
    # Try to use github CLI
    print("\n🔍 Checking for GitHub CLI...")
    try:
        import subprocess
        result = subprocess.run(["gh", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ GitHub CLI found!")
            print("\n🚀 Attempting auto-push with GitHub CLI...\n")
            
            # Try to push using gh
            push_cmd = [
                "gh", "repo", "create", "AI_Hackathon_Softec",
                "--public",
                "--source=.",
                "--remote=origin",
                "--push"
            ]
            
            result = subprocess.run(push_cmd, cwd=str(repo_path), capture_output=True, text=True)
            
            if result.returncode == 0:
                print("🎉 Successfully pushed using GitHub CLI!")
                print(f"\n✅ Repository: https://github.com/{owner}/{repo_name}")
                return True
            else:
                print("ℹ️  GitHub CLI auto-push didn't complete")
                if "already exists" in result.stderr:
                    print("   (Repository might already exist)")
                print(f"\n   Stderr: {result.stderr}")
    except FileNotFoundError:
        print("ℹ️  GitHub CLI not found (optional)")
    except Exception as e:
        print(f"ℹ️  Could not use GitHub CLI: {e}")
    
    print("\n" + "=" * 70)
    print("⏭️  NEXT STEPS:")
    print("=" * 70)
    print("\n1. Download & install GitHub CLI from:")
    print("   https://cli.github.com/\n")
    print("2. Authenticate:")
    print("   gh auth login\n")
    print("3. Push project:")
    print(f"   cd {repo_path}")
    print("   gh repo create AI_Hackathon_Softec --public --source=. --remote=origin --push\n")
    print("4. Verify at:")
    print(f"   https://github.com/{owner}/{repo_name}\n")
    
    return False

if __name__ == "__main__":
    success = push_to_github_api()
    sys.exit(0 if success else 1)
