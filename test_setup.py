#!/usr/bin/env python3
"""
Test script to validate SOCKS5 downloader functionality
"""

import sys
import os

def test_imports():
    """Test if required libraries can be imported"""
    try:
        import requests
        import socks
        print("✓ Required libraries are available")
        return True
    except ImportError as e:
        print(f"✗ Missing library: {e}")
        return False

def test_script_syntax():
    """Test if the main script has valid syntax"""
    try:
        import py_compile
        py_compile.compile('download_via_socks5.py', doraise=True)
        print("✓ Script syntax is valid")
        return True
    except py_compile.PyCompileError as e:
        print(f"✗ Syntax error: {e}")
        return False

def test_file_structure():
    """Test if required files exist"""
    required_files = ['download_via_socks5.py', 'requirements.txt']
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file} exists")
        else:
            print(f"✗ {file} missing")
            return False
    return True

def main():
    """Run all tests"""
    print("Running SOCKS5 Downloader Tests")
    print("=" * 40)
    
    tests = [
        ("File Structure", test_file_structure),
        ("Script Syntax", test_script_syntax),
        ("Library Imports", test_imports),
    ]
    
    all_passed = True
    for test_name, test_func in tests:
        print(f"\n{test_name}:")
        if not test_func():
            all_passed = False
    
    print("\n" + "=" * 40)
    if all_passed:
        print("✓ All tests passed!")
        print("\nTo run the downloader:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Run: python download_via_socks5.py")
        return 0
    else:
        print("✗ Some tests failed!")
        return 1

if __name__ == "__main__":
    sys.exit(main())