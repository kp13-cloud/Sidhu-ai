#!/usr/bin/env python3
"""
Sidhu AI NEXUS-RECON: Advanced Network Vulnerability & Port Intelligence Suite
Features:
- Subnet & Local Device Discovery
- High-Speed TCP Port Scanner (Common & Custom Ports)
- Banner Grabbing & Service Fingerprinting
- SSL/TLS Security Certificate Auditor
- Cyberpunk Terminal Interface with Interactive Dashboard
"""

import os
import sys
import socket
import ssl
import json
import concurrent.futures
from datetime import datetime

try:
    import pyfiglet
except ImportError:
    os.system("pip install pyfiglet")
    import pyfiglet

# Theme Colors
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
MAGENTA = "\033[95m"
RED = "\033[91m"
WHITE = "\033[97m"
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    135: "RPC",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    8080: "HTTP-Proxy",
    8443: "HTTPS-Alt"
}

def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

def print_banner():
    clear_screen()
    print(f"{RED}╔═════════════════════════════════════════════════════════════════╗{RESET}")
    print(f"{RED}║{RESET} {BOLD}{YELLOW}[!] SECURE NETWORK RECON: AUTHORIZED OPERATIONS ONLY{RESET}{RED}      ║{RESET}")
    print(f"{RED}╚═════════════════════════════════════════════════════════════════╝{RESET}")
    try:
        banner = pyfiglet.figlet_format("NEXUS-RECON", font="slant")
        print(CYAN + BOLD + banner + RESET)
    except:
        print(CYAN + BOLD + "=== NEXUS-RECON INTELLIGENCE SUITE ===" + RESET)
    print(MAGENTA + "╔═════════════════════════════════════════════════════════════════╗" + RESET)
    print(f"{MAGENTA}║{RESET} {GREEN}Advanced Port Scanner, Banner Grabber & SSL Auditor{RESET}       {MAGENTA}║{RESET}")
    print(MAGENTA + "╚═════════════════════════════════════════════════════════════════╝" + RESET)

def scan_port(target_ip, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1.0)
        result = s.connect_ex((target_ip, port))
        if result == 0:
            service = COMMON_PORTS.get(port, "UNKNOWN")
            banner = ""
            try:
                s.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
                banner = s.recv(1024).decode(errors='ignore').split('\n')[0].strip()
            except:
                pass
            s.close()
            return port, service, banner
        s.close()
    except:
        pass
    return None

def port_scanner_module():
    print(f"\n{CYAN}[*] === PORT SCANNER & SERVICE FINGERPRINTING ==="{RESET}")
    target = input(f"{YELLOW}[?] Enter Target IP or Hostname (default 127.0.0.1): {RESET}").strip()
    if not target:
        target = "127.0.0.1"

    try:
        target_ip = socket.gethostbyname(target)
    except Exception as e:
        print(f"{RED}[-] Resolution error: {e}{RESET}")
        input(f"\n{DIM}Press Enter to return...{RESET}")
        return

    print(f"\n{GREEN}[+] Target resolved: {WHITE}{target} ({target_ip}){RESET}")
    print(f"{CYAN}[*] Scanning common high-value ports (Concurrency enabled)...{RESET}\n")

    start_time = datetime.now()
    open_ports = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=30) as executor:
        futures = {executor.submit(scan_port, target_ip, port): port for port in COMMON_PORTS.keys()}
        for future in concurrent.futures.as_completed(futures):
            res = future.result()
            if res:
                port, service, banner = res
                open_ports.append((port, service, banner))
                banner_str = f" | Banner: {banner}" if banner else ""
                print(f"{GREEN}[OPEN] Port {port:<5} ({service}){banner_str}{RESET}")

    duration = datetime.now() - start_time
    print(f"\n{MAGENTA}-----------------------------------------------------------------{RESET}")
    print(f"{CYAN}[+] Scan completed in {duration.total_seconds():.2f} seconds.{RESET}")
    print(f"{GREEN}[+] Total open ports found: {len(open_ports)}{RESET}")
    print(f"{MAGENTA}-----------------------------------------------------------------{RESET}")
    input(f"\n{DIM}Press Enter to return to menu...{RESET}")

def ssl_auditor_module():
    print(f"\n{CYAN}[*] === SSL/TLS CERTIFICATE SECURITY AUDITOR ==="{RESET}")
    hostname = input(f"{YELLOW}[?] Enter Domain Name (e.g. google.com): {RESET}").strip()
    if not hostname:
        print(f"{RED}[-] Hostname cannot be empty.{RESET}")
        input(f"\n{DIM}Press Enter to return...{RESET}")
        return

    port = 443
    print(f"\n{CYAN}[*] Connecting to {hostname}:{port} via SSL/TLS...{RESET}")
    
    try:
        context = ssl.create_default_context()
        with socket.create_connection((hostname, port), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                cert = ssock.getpeercert()
                cipher = ssock.cipher()
                version = ssock.version()

                print(f"\n{GREEN}[+] SSL Handshake Successful!{RESET}")
                print(f"{YELLOW}[*] Protocol Version:{RESET} {WHITE}{version}{RESET}")
                print(f"{YELLOW}[*] Cipher Suite:{RESET}     {WHITE}{cipher[0]} ({cipher[1]} bits){RESET}")
                
                subject = dict(x[0] for x in cert.get('subject', []))
                issuer = dict(x[0] for x in cert.get('issuer', []))
                
                print(f"{YELLOW}[*] Issuer:{RESET}         {WHITE}{issuer.get('organizationName', 'Unknown')}{RESET}")
                print(f"{YELLOW}[*] Issued To (CN):{RESET}  {WHITE}{subject.get('commonName', 'Unknown')}{RESET}")
                print(f"{YELLOW}[*] Valid From:{RESET}     {WHITE}{cert.get('notBefore')}{RESET}")
                print(f"{YELLOW}[*] Valid Until:{RESET}    {WHITE}{cert.get('notAfter')}{RESET}")
                
    except Exception as e:
        print(f"{RED}[-] SSL Audit Error: {e}{RESET}")
    
    input(f"\n{DIM}Press Enter to return to menu...{RESET}")

def local_ip_info():
    print(f"\n{CYAN}[*] === LOCAL DEVICE & NETWORK TELEMETRY ==="{RESET}")
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        print(f"{GREEN}[+] Hostname:  {WHITE}{hostname}{RESET}")
        print(f"{GREEN}[+] Local IP:  {WHITE}{local_ip}{RESET}")
        
        # External IP check
        import urllib.request
        try:
            req = urllib.request.urlopen("https://api.ipify.org?format=json", timeout=3)
            ext_data = json.loads(req.read().decode())
            print(f"{GREEN}[+] Public IP: {WHITE}{ext_data.get('ip', 'Unknown')}{RESET}")
        except:
            print(f"{YELLOW}[!] Public IP: {WHITE}Unable to reach ipify.org{RESET}")
            
    except Exception as e:
        print(f"{RED}[-] Error fetching network info: {e}{RESET}")
    
    input(f"\n{DIM}Press Enter to return to menu...{RESET}")

def main():
    while True:
        print_banner()
        print(f"{WHITE}  [1] High-Speed Port Scanner & Service Fingerprinting{RESET}")
        print(f"{WHITE}  [2] SSL/TLS Security Certificate Auditor{RESET}")
        print(f"{WHITE}  [3] Local Device & Public IP Telemetry{RESET}")
        print(f"{RED}  [4] Exit Nexus-Recon{RESET}")
        
        choice = input(f"\n{CYAN}{BOLD}[nexus-recon]~# {RESET}").strip()
        
        if choice == '1':
            port_scanner_module()
        elif choice == '2':
            ssl_auditor_module()
        elif choice == '3':
            local_ip_info()
        elif choice == '4':
            print(f"\n{GREEN}[+] Exiting Nexus-Recon. Stay secure!{RESET}\n")
            sys.exit(0)
        else:
            print(f"{RED}[-] Invalid option. Try again.{RESET}")
            time.sleep(1)

if __name__ == '__main__':
    main()
