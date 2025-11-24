#!/usr/bin/env python3
"""
Download file via SOCKS5 proxy
"""

import requests
import sys
import os
from urllib.parse import urlparse

def download_file_via_socks5():
    """Download a file through SOCKS5 proxy using requests and pysocks"""
    
    # Configuration
    proxy_url = "socks5://140.192.150.5:51080"
    target_url = "http://abc.com/abc.bin"
    output_filename = "abc.bin"
    timeout = 30  # seconds
    
    # Set up proxy session
    session = requests.Session()
    session.proxies = {
        'http': proxy_url,
        'https': proxy_url
    }
    
    try:
        print(f"Starting download from {target_url}")
        print(f"Using SOCKS5 proxy: {proxy_url}")
        print(f"Timeout: {timeout} seconds")
        print("-" * 50)
        
        # Send HEAD request first to get file info
        try:
            head_response = session.head(target_url, timeout=timeout)
            if head_response.status_code == 200:
                content_length = head_response.headers.get('content-length')
                if content_length:
                    file_size = int(content_length)
                    print(f"File size: {file_size} bytes ({file_size / 1024 / 1024:.2f} MB)")
        except requests.exceptions.RequestException as e:
            print(f"Warning: Could not get file info: {e}")
        
        # Download the file
        print("Downloading file...")
        response = session.get(target_url, timeout=timeout, stream=True)
        response.raise_for_status()
        
        # Save to file
        downloaded_size = 0
        with open(output_filename, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    file.write(chunk)
                    downloaded_size += len(chunk)
                    print(f"\rDownloaded: {downloaded_size} bytes", end='', flush=True)
        
        print(f"\nDownload completed successfully!")
        print(f"File saved as: {output_filename}")
        print(f"Total size: {downloaded_size} bytes")
        
        # Verify file exists and has content
        if os.path.exists(output_filename) and os.path.getsize(output_filename) > 0:
            print(f"✓ File verification passed")
        else:
            print("✗ File verification failed")
            return False
            
    except requests.exceptions.ProxyError as e:
        print(f"✗ Proxy connection error: {e}")
        print("Please check if the SOCKS5 proxy is accessible and running.")
        return False
        
    except requests.exceptions.ConnectTimeout:
        print(f"✗ Connection timeout after {timeout} seconds")
        print("The proxy or target server may be unreachable.")
        return False
        
    except requests.exceptions.ReadTimeout:
        print(f"✗ Read timeout after {timeout} seconds")
        print("The download took too long to complete.")
        return False
        
    except requests.exceptions.ConnectionError as e:
        print(f"✗ Connection error: {e}")
        print("Network connectivity issue or server not responding.")
        return False
        
    except requests.exceptions.HTTPError as e:
        print(f"✗ HTTP error: {e}")
        print(f"Status code: {e.response.status_code if e.response else 'Unknown'}")
        return False
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Request error: {e}")
        return False
        
    except IOError as e:
        print(f"✗ File I/O error: {e}")
        return False
        
    except KeyboardInterrupt:
        print("\n✗ Download cancelled by user")
        if os.path.exists(output_filename):
            os.remove(output_filename)
            print("Partial file removed")
        return False
        
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False
    
    return True

def main():
    """Main function"""
    print("SOCKS5 File Downloader")
    print("=" * 30)
    
    # Check if required libraries are available
    try:
        import requests
        import socks
    except ImportError as e:
        print(f"✗ Missing required library: {e}")
        print("Please install: pip install requests pysocks")
        sys.exit(1)
    
    success = download_file_via_socks5()
    
    if success:
        print("\n✓ Download completed successfully!")
        sys.exit(0)
    else:
        print("\n✗ Download failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()