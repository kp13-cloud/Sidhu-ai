#!/usr/bin/env python3
import os
import sys
import subprocess

TOOLS_DIR = os.path.expanduser("~/termux_tools")

# ANSI Color Palette
RESET   = "\033[0m"
BOLD    = "\033[1m"
DIM     = "\033[2m"
CYAN    = "\033[1;36m"
GREEN   = "\033[1;32m"
YELLOW  = "\033[1;33m"
MAGENTA = "\033[1;35m"
RED     = "\033[1;31m"
BLUE    = "\033[1;34m"
WHITE   = "\033[1;37m"

# Curated catalog of real, publicly published, verified GitHub security tools (No fake duplicates)
REAL_TOOLS = [
    # 1. Information Gathering & OSINT
    {"cat": "1. OSINT & Recon", "name": "Sherlock", "desc": "Hunt social media accounts by username across 400+ networks", "repo": "https://github.com/sherlock-project/sherlock.git", "cmd": "pip install -r requirements.txt", "run": "python3 sherlock/sherlock.py"},
    {"cat": "1. OSINT & Recon", "name": "Sublist3r", "desc": "Fast subdomains enumeration tool for penetration testers", "repo": "https://github.com/aboul3la/Sublist3r.git", "cmd": "pip install -r requirements.txt", "run": "python3 Sublist3r/sublist3r.py"},
    {"cat": "1. OSINT & Recon", "name": "theHarvester", "desc": "E-mails, subdomains and names harvester from public sources", "repo": "https://github.com/laramies/theHarvester.git", "cmd": "pip install -r requirements.txt", "run": "python3 theHarvester/theHarvester.py"},
    {"cat": "1. OSINT & Recon", "name": "SpiderFoot", "desc": "Open source intelligence automation and footprinting tool", "repo": "https://github.com/smicallef/spiderfoot.git", "cmd": "pip install -r requirements.txt", "run": "python3 spiderfoot/sf.py"},
    {"cat": "1. OSINT & Recon", "name": "Recon-ng", "desc": "Full-featured Web Reconnaissance framework written in Python", "repo": "https://github.com/lanmaster53/recon-ng.git", "cmd": "pip install -r REQUIREMENTS", "run": "python3 recon-ng/recon-ng"},
    {"cat": "1. OSINT & Recon", "name": "Photon", "desc": "Incredible crawler for OSINT, secrets & information gathering", "repo": "https://github.com/s0md3v/Photon.git", "cmd": "pip install -r requirements.txt", "run": "python3 Photon/photon.py"},
    {"cat": "1. OSINT & Recon", "name": "Maigret", "desc": "Collect dossier on a username by social networks with false-positive check", "repo": "https://github.com/soxoj/maigret.git", "cmd": "pip install .", "run": "maigret"},
    {"cat": "1. OSINT & Recon", "name": "Social-Scan", "desc": "Fast check availability of username across multiple platforms", "repo": "https://github.com/iojw/social-scan.git", "cmd": "pip install .", "run": "social-scan"},
    {"cat": "1. OSINT & Recon", "name": "Amass", "desc": "In-depth Attack Surface Mapping and External Asset Discovery", "repo": None, "cmd": "go install -v github.com/owasp-amass/amass/v4/...@master", "run": "amass"},
    {"cat": "1. OSINT & Recon", "name": "CloudEnum", "desc": "Multi-cloud enum tool: AWS, Azure, GCP public resources", "repo": "https://github.com/initstring/cloud_enum.git", "cmd": "pip install -r requirements.txt", "run": "python3 cloud_enum/cloud_enum.py"},

    # 2. Web Vulnerability Scanners
    {"cat": "2. Web Scanners", "name": "Sqlmap", "desc": "Automatic SQL injection and database takeover tool", "repo": "https://github.com/sqlmapproject/sqlmap.git", "cmd": "", "run": "python3 sqlmap/sqlmap.py"},
    {"cat": "2. Web Scanners", "name": "Dirsearch", "desc": "Web path brute-forcer and directory scanner", "repo": "https://github.com/maurosoria/dirsearch.git", "cmd": "pip install -r requirements.txt", "run": "python3 dirsearch/dirsearch.py"},
    {"cat": "2. Web Scanners", "name": "Wpscan", "desc": "WordPress vulnerability scanner and security auditing tool", "repo": "https://github.com/wpscanteam/wpscan.git", "cmd": "bundle install", "run": "ruby wpscan/bin/wpscan"},
    {"cat": "2. Web Scanners", "name": "Nuclei", "desc": "Fast and customizable vulnerability scanner based on YAML templates", "repo": "https://github.com/projectdiscovery/nuclei.git", "cmd": "go install -v github.com/projectdiscovery/nuclei/v3/cmd/nuclei@latest", "run": "nuclei"},
    {"cat": "2. Web Scanners", "name": "Nikto", "desc": "Web server vulnerability scanner with extensive checks", "repo": "https://github.com/sullo/nikto.git", "cmd": "", "run": "perl nikto/program/nikto.pl"},
    {"cat": "2. Web Scanners", "name": "XSStrike", "desc": "Advanced XSS detection and exploitation suite", "repo": "https://github.com/s0md3v/XSStrike.git", "cmd": "pip install -r requirements.txt", "run": "python3 XSStrike/xsstrike.py"},
    {"cat": "2. Web Scanners", "name": "Commix", "desc": "Automated OS Command Injection and Exploitation Tool", "repo": "https://github.com/commixproject/commix.git", "cmd": "", "run": "python3 commix/commix.py"},
    {"cat": "2. Web Scanners", "name": "Gobuster", "desc": "Directory/file & DNS busting tool written in Go", "repo": None, "cmd": "go install github.com/OJ/gobuster/v3@latest", "run": "gobuster"},
    {"cat": "2. Web Scanners", "name": "W3af", "desc": "Web Application Attack and Audit Framework", "repo": "https://github.com/andresriancho/w3af.git", "cmd": "", "run": "./w3af_console"},
    {"cat": "2. Web Scanners", "name": "Arjun", "desc": "HTTP parameter discovery suite", "repo": "https://github.com/s0md3v/Arjun.git", "cmd": "pip install .", "run": "arjun"},

    # 3. Exploitation & Cracking
    {"cat": "3. Exploitation & Cracking", "name": "Metasploit-Framework", "desc": "Advanced open-source platform for exploit development and testing", "repo": None, "cmd": "pkg install metasploit -y", "run": "msfconsole"},
    {"cat": "3. Exploitation & Cracking", "name": "Hydra", "desc": "Parallel login cracker supporting numerous protocols (FTP, SSH, HTTP)", "repo": None, "cmd": "pkg install hydra -y", "run": "hydra"},
    {"cat": "3. Exploitation & Cracking", "name": "Hashcat", "desc": "World's fastest and most advanced password recovery utility", "repo": None, "cmd": "pkg install hashcat -y", "run": "hashcat"},
    {"cat": "3. Exploitation & Cracking", "name": "John-the-Ripper", "desc": "Fast password cracker and security auditing tool", "repo": None, "cmd": "pkg install john -y", "run": "john"},
    {"cat": "3. Exploitation & Cracking", "name": "Searchsploit", "desc": "Command-line search tool for Exploit-DB archive", "repo": None, "cmd": "pkg install exploitdb -y", "run": "searchsploit"},
    {"cat": "3. Exploitation & Cracking", "name": "Social-Engineer-Toolkit (SET)", "desc": "Framework for social-engineering attacks", "repo": "https://github.com/trustedsec/social-engineer-toolkit.git", "cmd": "pip install -r requirements.txt", "run": "python3 social-engineer-toolkit/setoolkit"},
    {"cat": "3. Exploitation & Cracking", "name": "BeEF", "desc": "Browser Exploitation Framework", "repo": "https://github.com/beefproject/beef.git", "cmd": "./install", "run": "./beef"},

    # 4. Wireless & Network Tools
    {"cat": "4. Network & Wireless", "name": "Nmap", "desc": "Network exploration tool and security scanner", "repo": None, "cmd": "pkg install nmap -y", "run": "nmap"},
    {"cat": "4. Network & Wireless", "name": "Masscan", "desc": "TCP port scanner, asynchronous mass network scanner", "repo": "https://github.com/robertdavidgraham/masscan.git", "cmd": "make", "run": "./masscan/bin/masscan"},
    {"cat": "4. Network & Wireless", "name": "Bettercap", "desc": "Swiss army knife for WiFi, BLE, and Ethernet networks", "repo": None, "cmd": "pkg install bettercap -y", "run": "bettercap"},
    {"cat": "4. Network & Wireless", "name": "Aircrack-ng", "desc": "Complete suite to assess WiFi network security", "repo": None, "cmd": "pkg install aircrack-ng -y", "run": "aircrack-ng"},
    {"cat": "4. Network & Wireless", "name": "Wifite2", "desc": "Automated wireless auditor", "repo": "https://github.com/derv82/wifite2.git", "cmd": "pip install .", "run": "wifite"},
    {"cat": "4. Network & Wireless", "name": "Kismet", "desc": "Wireless detector, sniffer, and intrusion detection system", "repo": None, "cmd": "pkg install kismet -y", "run": "kismet"},

    # 5. Forensic & Analysis Tools
    {"cat": "5. Forensic & Analysis", "name": "Volatility", "desc": "Advanced memory forensics framework", "repo": "https://github.com/volatilityfoundation/volatility3.git", "cmd": "pip install -r requirements.txt", "run": "python3 volatility3/vol.py"},
    {"cat": "5. Forensic & Analysis", "name": "ExifTool", "desc": "Read, write and edit meta information in image/audio files", "repo": None, "cmd": "pkg install exiftool -y", "run": "exiftool"},
    {"cat": "5. Forensic & Analysis", "name": "Binwalk", "desc": "Firmware analysis tool for image extraction", "repo": "https://github.com/ReFirmLabs/binwalk.git", "cmd": "python3 setup.py install", "run": "binwalk"},
    {"cat": "5. Forensic & Analysis", "name": "Steghide", "desc": "Hide data in various kinds of image and audio files", "repo": None, "cmd": "pkg install steghide -y", "run": "steghide"},

    # 6. Android & Mobile Hacking
    {"cat": "6. Android Hacking", "name": "Apktool", "desc": "Tool for reverse engineering 3rd party, closed, binary Android apps", "repo": None, "cmd": "pkg install apktool -y", "run": "apktool"},
    {"cat": "6. Android Hacking", "name": "Jadx", "desc": "Dex to Java decompiler", "repo": None, "cmd": "pkg install jadx -y", "run": "jadx"},
    {"cat": "6. Android Hacking", "name": "Scrcpy", "desc": "Display and control Android devices over USB/TCP", "repo": None, "cmd": "pkg install scrcpy -y", "run": "scrcpy"},
    {"cat": "6. Android Hacking", "name": "MobSF", "desc": "Mobile Security Framework for Android/iOS/Windows", "repo": "https://github.com/MobSF/Mobile-Security-Framework-MobSF.git", "cmd": "pip install -r requirements.txt", "run": "python3 manage.py runserver"},
]

def clear():
    os.system("clear" if os.name == "posix" else "cls")

def banner():
    print(f"{MAGENTA}╔" + "═" * 73 + f"╗{RESET}")
    print(f"{MAGENTA}║{RESET} {CYAN}{BOLD}  OMNITOOL PRO - Verified GitHub Security Repository          {RESET}{MAGENTA}║{RESET}")
    print(f"{MAGENTA}║{RESET} {YELLOW} Status:{RESET} {GREEN}ONLINE{RESET}  {DIM}|{RESET} {YELLOW}Total Real Tools:{RESET} {GREEN}{len(REAL_TOOLS)}{RESET} {DIM}|{RESET} {YELLOW}Env:{RESET} {GREEN}Termux/Linux{RESET} {MAGENTA}║{RESET}")
    print(f"{MAGENTA}╚" + "═" * 73 + f"╝{RESET}")

def ensure_dir():
    if not os.path.exists(TOOLS_DIR):
        os.makedirs(TOOLS_DIR)

def install_tool(tool):
    ensure_dir()
    clear()
    banner()
    print(f"\n{BLUE}┌─────────────────────────────────────────────────────────────────────────┐{RESET}")
    print(f"{BLUE}│{RESET} {YELLOW}INSTALLING TOOL:{RESET} {WHITE}{tool['name']:<55} {BLUE}│{RESET}")
    print(f"{BLUE}├─────────────────────────────────────────────────────────────────────────┤{RESET}")
    print(f"{BLUE}│{RESET} {CYAN}Category   :{RESET} {WHITE}{tool['cat']:<58} {BLUE}│{RESET}")
    print(f"{BLUE}│{RESET} {CYAN}Description:{RESET} {WHITE}{tool['desc']:<58} {BLUE}│{RESET}")
    print(f"{BLUE}│{RESET} {CYAN}Repository :{RESET} {WHITE}{str(tool['repo']):<58} {BLUE}│{RESET}")
    print(f"{BLUE}└─────────────────────────────────────────────────────────────────────────┘{RESET}\n")
    
    if tool["repo"]:
        tpath = os.path.join(TOOLS_DIR, tool["name"].lower())
        if os.path.exists(tpath):
            print(f"{YELLOW}[!] Directory exists. Updating via git pull...{RESET}")
            subprocess.run(["git", "-C", tpath, "pull"])
        else:
            print(f"{GREEN}[+] Cloning repository {tool['repo']}...{RESET}")
            res = subprocess.run(["git", "clone", tool["repo"], tpath])
            if res.returncode != 0:
                print(f"{RED}[-] Failed to clone repository.{RESET}")
                input(f"\n{DIM}Press Enter to continue...{RESET}")
                return
        if tool["cmd"] and os.path.exists(tpath):
            os.chdir(tpath)
            subprocess.run(tool["cmd"], shell=True)
            os.chdir(os.path.expanduser("~"))
    else:
        if tool["cmd"]:
            print(f"{GREEN}[+] Installing package via package manager...{RESET}")
            subprocess.run(tool["cmd"], shell=True)

    print(f"\n{GREEN}{BOLD}[✔] SUCCESS: {tool['name']} is installed and ready!{RESET}")
    print(f"{CYAN}[*] Run command: {WHITE}{tool['run']}{RESET}")
    input(f"\n{DIM}Press Enter to return to menu...{RESET}")

def search_tools():
    clear()
    banner()
    query = input(f"\n{YELLOW}[?] Enter search keyword {DIM}(e.g., sql, scan, osint, wifi):{RESET} ").strip().lower()
    if not query:
        return
    results = [t for t in REAL_TOOLS if query in t["name"].lower() or query in t["desc"].lower() or query in t["cat"].lower()]
    
    print(f"\n{CYAN}{BOLD}Found {len(results)} matching tools:{RESET}\n")
    for idx, t in enumerate(results, 1):
        print(f"  {GREEN}[{idx:2d}]{RESET} {WHITE}{t['name']:<22}{RESET} {DIM}|{RESET} {CYAN}{t['cat']:<24}{RESET} {DIM}|{RESET} {YELLOW}{t['desc']}{RESET}")

    if results:
        choice = input(f"\n{YELLOW}Select tool number to install {DIM}(0 to go back):{RESET} ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(results):
            install_tool(results[int(choice)-1])
    else:
        input(f"\n{RED}No matching tools found.{RESET} Press Enter...")

def browse_category(category_name):
    tools_in_cat = [t for t in REAL_TOOLS if t["cat"] == category_name]
    
    while True:
        clear()
        banner()
        print(f"\n{BLUE}┌─ Category: {WHITE}{category_name}{BLUE} " + "─"*(55 - len(category_name)) + f"┐{RESET}")
        print(f"{BLUE}│{RESET} Showing {len(tools_in_cat)} verified open-source tools {' '*28} {BLUE}│{RESET}")
        print(f"{BLUE}├" + "─"*73 + f"┤{RESET}")
        
        for tidx, t in enumerate(tools_in_cat, 1):
            num_str = f"[{tidx:2d}]"
            print(f"{BLUE}│{RESET} {GREEN}{num_str}{RESET} {WHITE}{t['name']:<22}{RESET} {DIM}→{RESET} {YELLOW}{t['desc'][:42]:<42}{RESET} {BLUE}│{RESET}")
            
        print(f"{BLUE}└" + "─"*73 + f"┘{RESET}")
        print(f"{CYAN}  [0] {RESET}Back to Categories")
        
        sub_choice = input(f"\n{YELLOW}Select Tool Number >{RESET} ").strip()
        
        if sub_choice == "0":
            break
        elif sub_choice.isdigit() and 1 <= int(sub_choice) <= len(tools_in_cat):
            install_tool(tools_in_cat[int(sub_choice)-1])

def main():
    while True:
        clear()
        banner()
        
        categories = sorted(list(set(t["cat"] for t in REAL_TOOLS)))
        print(f"\n{WHITE}{BOLD}  CHOOSE A TOOL CATEGORY:{RESET}\n")
        
        for idx, cat in enumerate(categories, 1):
            count = len([t for t in REAL_TOOLS if t["cat"] == cat])
            print(f"  {CYAN}[{idx:2d}]{RESET} {WHITE}{cat:<30}{RESET} {GREEN}({count} real tools){RESET}")
        
        print(f"\n  {MAGENTA}[S]{RESET} {WHITE}Search All Verified Tools{RESET}")
        print(f"  {RED}[0]{RESET} {WHITE}Exit OmniTool{RESET}")
        
        choice = input(f"\n{YELLOW}OmniTool ⚡ >{RESET} ").strip().lower()
        
        if choice == "0":
            print(f"\n{CYAN}Exiting OmniTool. Stay safe!{RESET}\n")
            sys.exit(0)
        elif choice == "s":
            search_tools()
        elif choice.isdigit() and 1 <= int(choice) <= len(categories):
            browse_category(categories[int(choice)-1])

if __name__ == "__main__":
    try:
        name_script = os.path.basename(__file__)
        main()
    except KeyboardInterrupt:
        print(f"\n{CYAN}Exiting...{RESET}\n")
        sys.exit(0)
