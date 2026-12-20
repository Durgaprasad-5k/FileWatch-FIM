# FileWatch: File Integrity Monitor (Week 1)

A beginner Python script built for Week 1 of my SkillMe Cybersecurity Internship that computes SHA-256 (and optional SHA-1) cryptographic hashes for files in a local folder.

## Legal & Ethical Disclaimer
Scanning, monitoring, or attacking systems and folders you do not own or do not have explicit written permission to test is illegal. This tool is strictly designed for educational use and only monitors my own local `test_folder`.

## How It Works
- Opens files in binary mode (`rb`) so it works on any file type.
- Reads files in 4096-byte chunks to keep memory usage low on large files.
- Handles missing or unreadable files gracefully without crashing.

## Usage
```bash
python hasher.py