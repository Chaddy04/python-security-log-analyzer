# Python Security Log Analyzer

A simple Python-based cybersecurity tool that analyzes authentication logs and detects suspicious login activity based on repeated failed login attempts from the same IP address.

## Project Overview

This project simulates a basic security monitoring system that scans log files for failed login attempts. It identifies IP addresses that repeatedly attempt to authenticate, which could indicate brute-force attacks.

The script parses log data and flags IP addresses that exceed a defined threshold of failed login attempts.

## Features

- Parses authentication log files
- Detects repeated failed login attempts
- Identifies potentially malicious IP addresses
- Simple and lightweight Python implementation

## Technologies Used

- Python
- Regular Expressions (Regex)
- Log file parsing

## How It Works

The script reads a log file containing authentication events. It searches for entries indicating failed login attempts and extracts the associated IP address.

If an IP address exceeds a defined number of failed attempts, it is flagged as suspicious.

## Example Output

Suspicious IP addresses:

192.168.1.10 -> 4 failed login attempts


## How to Run the Project

1. Clone the repository
git clone https://github.com/Chaddy04/python-security-log-analyzer.git


2. Navigate to the project folder
cd python-security-log-analyzer


3. Run the script
python3 analyzer.py


## Future Improvements

- Real-time log monitoring
- Integration with cloud logging services
- Alerting system for suspicious activity
- Visualization dashboard

## Author

Richard Bola-Owoseni  
MSc Cybersecurity Student  
AWS Certified Cloud Practitioner
