#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Push entire project to GitHub using GitPython
"""

import os
import sys
import io
from pathlib import Path

# Fix Unicode/emoji output on Windows console
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from git import Repo, Actor
import getpass

def push_to_github():
    """Initialize git repo and push to GitHub"""
    
    repo_path = r"c:\Users\Lenovo\OneDrive\Desktop\AI-Hack"
    github_url = "https://github.com/umarasghar4/AI_Hackathon_Softec.git"
    
    print("🚀 PUSHING PROJECT TO GITHUB")
    print("=" * 70)
    print(f"📁 Repo path: {repo_path}")
    print(f"🔗 GitHub URL: {github_url}\n")
    
    try:
        # Check if repo already exists
        if os.path.exists(os.path.join(repo_path, '.git')):
            print("✅ Git repo already initialized")
            repo = Repo(repo_path)
        else:
            print("🔄 Initializing git repo...")
            repo = Repo.init(repo_path)
            print("✅ Git repo initialized")
        
        # Configure git (if needed)
        with repo.config_writer() as git_config:
            git_config.set_value("user", "name", "AI Hackathon Bot").release()
            git_config.set_value("user", "email", "bot@aihackathon.dev").release()
        
        # Check for existing remote
        if 'origin' in [r.name for r in repo.remotes]:
            print("✅ Remote 'origin' already exists")
            origin = repo.remote('origin')
        else:
            print("🔄 Adding remote origin...")
            origin = repo.create_remote('origin', github_url)
            print("✅ Remote origin added")
        
        # Create .gitignore if it doesn't exist
        gitignore_path = os.path.join(repo_path, '.gitignore')
        if not os.path.exists(gitignore_path):
            print("🔄 Creating .gitignore...")
            with open(gitignore_path, 'w') as f:
                f.write("""# Virtual environments
.venv/
venv/
env/

# Python cache
__pycache__/
*.py[cod]
*$py.class
*.so

# IDE
.vscode/
.idea/
*.swp

# OS
.DS_Store
Thumbs.db

# Project specific
*.json
!package.json
.env
.env.local
ranked_opportunities.json

# Temporary
*.tmp
*.log
""")
            print("✅ .gitignore created")
        
        # Get all Python and documentation files
        files_to_add = []
        
        # Python files
        for pattern in ['*.py', '*.md', '*.txt', '*.sh', '*.bat', 'requirements.txt']:
            for file in Path(repo_path).glob(pattern):
                if file.is_file() and not file.name.startswith('.'):
                    rel_path = str(file.relative_to(repo_path))
                    if '.venv' not in rel_path and '__pycache__' not in rel_path:
                        files_to_add.append(rel_path)
        
        # Add .gitignore
        files_to_add.append('.gitignore')
        
        # Remove duplicates
        files_to_add = sorted(list(set(files_to_add)))
        
        print(f"\n📝 Files to add ({len(files_to_add)} files):")
        for file in files_to_add:
            print(f"   - {file}")
        
        # Stage files
        print("\n🔄 Staging files...")
        repo.index.add(files_to_add)
        print("✅ Files staged")
        
        # Check if there are changes
        if not repo.is_dirty(index=True):
            print("\n⚠️  No changes to commit")
            print("Checking for existing commits...")
            try:
                if repo.head.is_valid():
                    print("✅ Repo has existing commits")
            except:
                print("ℹ️  No commits yet")
        
        # Commit
        print("\n🔄 Creating commit...")
        try:
            actor = Actor("AI Hackathon Bot", "bot@aihackathon.dev")
            commit = repo.index.commit(
                "🎯 Initial commit: Opportunity Inbox Copilot - AI Hackathon SOFTEC 2026\n\n"
                "✨ Features:\n"
                "- Email extraction & spam filtering\n"
                "- Deterministic scoring engine (Fit + Urgency + Completeness)\n"
                "- Ranked opportunities with explanations\n"
                "- Interactive Streamlit web interface\n"
                "- Demo launcher (no API key needed)\n"
                "- Comprehensive documentation\n\n"
                "📝 Includes:\n"
                "- opportunity_copilot.py: Core library\n"
                "- streamlit_app.py: Web interface\n"
                "- demo_launcher.py: Mock data demo\n"
                "- Complete setup guides and docs",
                author=actor,
                committer=actor
            )
            print(f"✅ Commit created: {commit.hexsha[:8]}")
        except Exception as e:
            if "nothing to commit" in str(e):
                print("ℹ️  Nothing new to commit")
            else:
                raise
        
        # Push to GitHub
        print("\n🔄 Pushing to GitHub...")
        print("⚠️  Note: If this is your first push, you may need to authenticate.")
        print("   GitHub will open a browser window or show authentication prompt.\n")
        
        try:
            origin.push()
            print("✅ Push successful!")
        except Exception as e:
            error_str = str(e)
            if "401" in error_str or "403" in error_str or "not authenticated" in error_str.lower():
                print("🔐 Authentication required!")
                print("\n   Option 1 (Recommended): Use GitHub CLI")
                print("   - Download: https://cli.github.com/")
                print("   - Run: gh auth login")
                print("   - Then: try again\n")
                print("   Option 2: Use SSH keys")
                print("   - https://docs.github.com/en/authentication/connecting-to-github-with-ssh\n")
                print("   Option 3: Personal Access Token (deprecated)")
                print("   - https://github.com/settings/tokens\n")
                return False
            elif "git" in error_str.lower() and "not found" in error_str.lower():
                print("❌ Git command failed - git may not be installed")
                print("\n   To fix: Download and install Git for Windows")
                print("   https://git-scm.com/download/win\n")
                return False
            else:
                print(f"❌ Push failed: {error_str}\n")
                return False
        
        print("\n" + "=" * 70)
        print("🎉 PROJECT SUCCESSFULLY PUSHED TO GITHUB!")
        print("=" * 70)
        print(f"\n🔗 Repository URL: {github_url}")
        print("\n✅ All files have been pushed:")
        print(f"   - {len(files_to_add)} files committed")
        print("   - Documentation included")
        print("   - Ready for collaboration\n")
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = push_to_github()
    sys.exit(0 if success else 1)
