#!/usr/bin/env python3
"""
Analyze the structure of $I info files to understand the format better
"""

import struct
from pathlib import Path
import sys

def hex_dump(data, offset=0, length=None):
    """Create a hex dump of binary data"""
    if length is None:
        length = len(data)
    
    lines = []
    for i in range(0, min(length, len(data)), 16):
        hex_part = ' '.join(f'{b:02x}' for b in data[i:i+16])
        ascii_part = ''.join(chr(b) if 32 <= b <= 126 else '.' for b in data[i:i+16])
        lines.append(f'{offset+i:08x}: {hex_part:<48} |{ascii_part}|')
    
    return '\n'.join(lines)

def analyze_info_file(file_path):
    """Analyze a $I info file structure"""
    print(f"Analyzing: {file_path}")
    print("=" * 60)
    
    try:
        with open(file_path, 'rb') as f:
            data = f.read()
        
        print(f"File size: {len(data)} bytes")
        print()
        
        # Show hex dump
        print("Hex dump:")
        print(hex_dump(data))
        print()
        
        if len(data) >= 24:
            # Parse header
            version = struct.unpack('<Q', data[0:8])[0]
            file_size = struct.unpack('<Q', data[8:16])[0]
            deletion_time = struct.unpack('<Q', data[16:24])[0]
            
            print(f"Version: {version}")
            print(f"File size: {file_size}")
            print(f"Deletion time (raw): {deletion_time}")
            
            # Convert deletion time
            if deletion_time > 0:
                from datetime import datetime
                deletion_datetime = datetime.fromtimestamp((deletion_time - 116444736000000000) / 10000000)
                print(f"Deletion time: {deletion_datetime}")
            
            print()
            
            # Analyze path data
            if len(data) > 24:
                path_data = data[24:]
                print(f"Path data length: {len(path_data)} bytes")
                print("Path data hex dump:")
                print(hex_dump(path_data))
                print()
                
                # Try different decoding methods
                print("Decoding attempts:")
                
                # Method 1: UTF-16LE
                try:
                    decoded = path_data.decode('utf-16le').rstrip('\x00')
                    print(f"UTF-16LE: '{decoded}'")
                except Exception as e:
                    print(f"UTF-16LE failed: {e}")
                
                # Method 2: UTF-8
                try:
                    decoded = path_data.decode('utf-8').rstrip('\x00')
                    print(f"UTF-8: '{decoded}'")
                except Exception as e:
                    print(f"UTF-8 failed: {e}")
                
                # Method 3: Look for null-terminated strings
                null_pos = path_data.find(b'\x00\x00')
                if null_pos > 0:
                    try:
                        decoded = path_data[:null_pos].decode('utf-16le')
                        print(f"UTF-16LE (null-term): '{decoded}'")
                    except Exception as e:
                        print(f"UTF-16LE (null-term) failed: {e}")
        
    except Exception as e:
        print(f"Error analyzing file: {e}")

def main():
    """Find and analyze $I files"""
    recycle_bin_path = Path("C:\\$Recycle.Bin")
    
    if not recycle_bin_path.exists():
        print("Recycle Bin not found")
        return
    
    # Find user folders
    for user_folder in recycle_bin_path.iterdir():
        if user_folder.is_dir() and not user_folder.name.startswith('.'):
            print(f"Checking user folder: {user_folder}")
            
            try:
                # Find $I files
                info_files = list(user_folder.glob('$I*'))
                if info_files:
                    print(f"Found {len(info_files)} info files")
                    
                    # Analyze first few files
                    for i, info_file in enumerate(info_files[:3]):
                        print()
                        analyze_info_file(info_file)
                        if i < len(info_files) - 1:
                            print("\n" + "="*60 + "\n")
                    break
            except PermissionError:
                print(f"Permission denied for {user_folder}")
                continue

if __name__ == "__main__":
    main()