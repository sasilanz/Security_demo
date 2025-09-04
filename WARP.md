# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project Context

This is an **educational cybersecurity demonstration project** for an IT course focused on password sniffing techniques and network security analysis. The project is designed to teach students about network vulnerabilities and security best practices in a controlled environment.

**⚠️ CRITICAL: This project contains tools and demonstrations for educational purposes only. All tools should only be used in authorized test environments, virtual machines, or networks you own.**

## Architecture Overview

The project follows a simple educational structure:
- `src/` - Core demonstration tools and utilities (currently minimal, with room for expansion)
- `examples/` - Demonstration applications, including an intentionally vulnerable Flask web app
- `scripts/` - Environment setup and automation scripts  
- `docs/` - Course materials and documentation

The main demonstration centers around `examples/demo_webapp.py`, which provides an intentionally insecure Flask application that transmits login credentials in plain text for educational packet capture demonstrations.

## Common Commands

### Environment Setup
```bash
# Initial setup (creates venv and installs dependencies)
./scripts/setup.sh

# Manual activation of virtual environment
source venv/bin/activate

# Install/update dependencies
pip install -r requirements.txt
```

### Running the Demo Application
```bash
# Run the vulnerable demo web app (educational purposes only)
python examples/demo_webapp.py

# The app runs on http://localhost:5000 and listens on all interfaces (0.0.0.0)
# This allows network traffic capture from other machines in the test network
```

### Development and Testing
```bash
# Format code with Black
black src/ examples/ --line-length 88

# Run tests (when implemented)
pytest

# Install in development mode (for src/ modules)
pip install -e .
```

### Network Analysis (Educational Context)
```bash
# Capture HTTP traffic for analysis (requires appropriate permissions)
# Note: These are examples for educational environments only
tcpdump -i any -s 0 -w capture.pcap port 5000

# Alternative with specific interface
tcpdump -i en0 -s 0 -w demo_traffic.pcap host localhost and port 5000
```

## Key Dependencies

- **scapy==2.5.0** - Python packet manipulation library for network analysis demonstrations  
- **pyshark==0.6** - Python wrapper for Wireshark for packet analysis
- **flask==2.3.3** - Web framework for the vulnerable demo application
- **requests==2.31.0** - HTTP client for testing the demo application
- **pytest==7.4.3** - Testing framework
- **black==23.9.1** - Code formatter

## Development Guidelines

### Security and Ethics
- All network analysis tools must only be used in authorized test environments
- Never test on production networks or systems you don't own
- Always include educational disclaimers in any new tools or examples
- Network capture files (*.pcap, *.pcapng) are gitignored for security

### Code Standards
- Use Black formatting for Python code
- Include educational warnings and disclaimers in all tools
- Document the educational purpose of each demonstration
- Follow the existing pattern of explicit educational warnings in demo applications

### File Naming and Structure
- Network capture files go in gitignored `captures/` directory
- Demo applications go in `examples/` with descriptive names
- Core tools and utilities belong in `src/`
- All scripts should be executable and include appropriate shebangs

## Educational Context Notes

The project covers these main learning areas:
1. **Network Basics** - TCP/IP, HTTP vs HTTPS, protocol security
2. **Password Sniffing Techniques** - Passive monitoring, MITM attacks  
3. **Tools and Technologies** - Wireshark, Scapy, network simulation
4. **Defense Mechanisms** - Encryption, VPNs, detection methods

The demo web application intentionally uses HTTP instead of HTTPS and prints credentials to demonstrate how unencrypted traffic can be intercepted and analyzed.
