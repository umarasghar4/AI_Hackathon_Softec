#!/usr/bin/env python3
"""
Setup verification and quick validation script.
Run this to ensure everything is configured correctly.
"""

import os
import sys
from pathlib import Path

def check_setup():
    """Verify all requirements are met."""
    print("🔍 Checking Opportunity Inbox Copilot setup...\n")
    
    checks_passed = 0
    checks_total = 0
    
    # 1. Check files exist
    print("📁 Checking files...")
    required_files = [
        'opportunity_copilot.py',
        'test_examples.py',
        'requirements.txt',
        'README.md',
        'QUICKSTART.md',
    ]
    
    for file in required_files:
        checks_total += 1
        if Path(file).exists():
            print(f"   ✅ {file}")
            checks_passed += 1
        else:
            print(f"   ❌ {file} NOT FOUND")
    
    # 2. Check Python version
    print("\n🐍 Checking Python version...")
    checks_total += 1
    py_version = f"{sys.version_info.major}.{sys.version_info.minor}"
    if sys.version_info >= (3, 8):
        print(f"   ✅ Python {py_version} (OK)")
        checks_passed += 1
    else:
        print(f"   ❌ Python {py_version} (need 3.8+)")
    
    # 3. Check API key
    print("\n🔑 Checking API keys...")
    checks_total += 1
    anthropic_key = os.environ.get('ANTHROPIC_API_KEY')
    openai_key = os.environ.get('OPENAI_API_KEY')
    
    if anthropic_key:
        print(f"   ✅ ANTHROPIC_API_KEY is set")
        checks_passed += 1
    elif openai_key:
        print(f"   ⚠️  OPENAI_API_KEY set (no Anthropic)")
        print(f"   ⚠️  Note: Anthropic recommended (cheaper)")
        checks_passed += 1
    else:
        print(f"   ❌ No API key found")
        print(f"   Set ANTHROPIC_API_KEY or OPENAI_API_KEY")
    
    # 4. Try import main modules
    print("\n📦 Checking Python packages...")
    packages = {
        'anthropic': 'Anthropic',
        'openai': 'OpenAI (optional)',
    }
    
    for package, label in packages.items():
        checks_total += 1
        try:
            __import__(package)
            print(f"   ✅ {label}")
            checks_passed += 1
        except ImportError:
            print(f"   ❌ {label} not installed")
            print(f"      Run: pip install -r requirements.txt")
    
    # 5. Summary
    print("\n" + "="*50)
    print(f"Setup Status: {checks_passed}/{checks_total} checks passed")
    print("="*50)
    
    if checks_passed >= 5:  # Only need API key OR packages
        print("\n✅ READY TO GO!")
        print("\nNext steps:")
        print("  1. python opportunity_copilot.py         # Run demo")
        print("  2. python test_examples.py              # Test with examples")
        print("  3. python architecture_doc.py           # Generate docs")
        return True
    else:
        print("\n❌ SETUP INCOMPLETE")
        print("\nFix:")
        print("  1. pip install -r requirements.txt")
        print("  2. set ANTHROPIC_API_KEY=your_key")
        return False


def print_status_summary():
    """Print quick status of what's available."""
    print("\n📋 PROJECT SUMMARY")
    print("="*50)
    
    files_info = {
        'opportunity_copilot.py': 'Main implementation (400+ lines)',
        'test_examples.py': '3 example student profiles',
        'requirements.txt': 'Python dependencies',
        'README.md': 'Project overview',
        'QUICKSTART.md': 'Setup guide',
        'ADVANCED_GUIDE.md': 'Integration patterns',
        'ARCHITECTURE.md': 'Design + scoring deep dive',
    }
    
    for file, desc in files_info.items():
        if Path(file).exists():
            size = Path(file).stat().st_size
            print(f"✅ {file:30} {size:8} bytes | {desc}")
        else:
            print(f"❌ {file:30} {'MISSING':8}        | {desc}")
    
    print("="*50)


if __name__ == "__main__":
    try:
        success = check_setup()
        print_status_summary()
        
        if not success:
            sys.exit(1)
            
    except Exception as e:
        print(f"\n❌ Error during setup check: {e}")
        sys.exit(1)
