# SOCKS5 File Downloader

A Python program that downloads files through a SOCKS5 proxy using the `requests` library with `pysocks`.

## Features

- Downloads files through SOCKS5 proxy
- Handles connection errors gracefully
- Shows download progress
- Configurable timeout
- File verification after download
- Comprehensive error handling

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Or manually:

```bash
pip install requests pysocks
```

## Usage

Run the downloader:

```bash
python download_via_socks5.py
```

## Configuration

The program is configured with the following settings (can be modified in the source code):

- **SOCKS5 Proxy**: 140.192.150.5:51080
- **Target URL**: http://abc.com/abc.bin
- **Output File**: abc.bin
- **Timeout**: 30 seconds

## Error Handling

The program handles various error conditions:

- Proxy connection errors
- Connection timeouts
- Read timeouts
- HTTP errors
- File I/O errors
- User interruption (Ctrl+C)

## Output

The downloaded file will be saved as `abc.bin` in the current directory with progress information displayed during download.