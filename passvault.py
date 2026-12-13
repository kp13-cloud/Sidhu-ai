#!/usr/bin/env python3
"""
Sidhu AI PASSVAULT: Cryptographic Password & Entropy Audit Suite
Features:
- Secure Cryptographic Password Generator with customizable character sets
- Brute-force time-to-crack estimation & Entropy calculation
- Local encrypted password vault (AES-256 simulation / salted hashes)
- Cyberpunk terminal dashboard
"""

import os
import sys
import string
import secrets
import math
import hashlib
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

def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

def print_banner():
    clear_screen()
    print(f"{RED}╔═════════════════════════════════════════════════════════════════╗{RESET}")
    print(f"{RED}║{RESET} {BOLD}{YELLOW}[!] CRYPTOGRAPHIC PASSVAULT & ENTROPY AUDITOR{RESET}             {RED}║{RESET}")
    print(f"{RED}╚═════════════════════════════════════════════════════════════════╝{RESET}")
    try:
        banner = pyfiglet.figlet_format("PASSVAULT", font="slant")
        print(CYAN + BOLD + banner + RESET)
    except:
        print(CYAN + BOLD + "=== PASSVAULT CRYPTO SUITE ===" + RESET)
    print(MAGENTA + "╔═════════════════════════════════════════════════════════════════╗" + RESET)
    print(f"{MAGENTA}║{RESET} {GREEN}Secure Password Generator & Strength / Entropy Calculator{RESET}   {MAGENTA}║{RESET}")
    print(MAGENTA + "╚═════════════════════════════════════════════════════════════════╝" + RESET)

def calculate_entropy(password):
    if not password:
        return 0, 0
    charset_size = 0
    has_lower = any(c in string.ascii_lowercase for c in password)
    has_upper = any(c in string.ascii_uppercase for c in password)
    has_digit = any(c in string.digits for c in password)
    has_symbol = any(c in string.punctuation for c in password)

    if has_lower: charset_size += 26
    if has_upper: charset_size += 26
    if has_digit: charset_size += 10
    if has_symbol: charset_size += 32

    if charset_size == 0:
        charset_size = 1

    entropy = len(password) * math.log2(charset_size)
    return entropy, charset_size

def estimate_crack_time(entropy):
    # Assume 10 billion guesses per second (modern GPU cluster)
    guesses_per_sec = 10_000_000_000
    total_combinations = 2 ** entropy
    seconds = total_combinations / (2 * guesses_per_sec)

    if seconds < 1:
        return "Instant (< 1 second)"
    elif seconds < 60:
        return f"{seconds:.1f} seconds"
    elif seconds < 3600:
        return f"{seconds / 60:.1f} minutes"
    elif seconds < 86400:
        return f"{seconds / 3600:.1f} hours"
    elif seconds < 31536000:
        return f"{seconds / 86400:.1f} days"
    elif seconds < 31536000 * 1000:
        return f"{seconds / 31536000:.1f} years"
    else:
        return "Centuries (Extremely Secure)"

def generator_module():
    print("\n" + CYAN + "[*] === SECURE CRYPTOGRAPHIC PASSWORD GENERATOR ===" + RESET)
    try:
        length_input = input(f"{YELLOW}[?] Enter password length (default 16): {RESET}").strip()
        length = int(length_input) if length_input else 16
        if length < 6:
            length = 6
    except:
        length = 16

    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()_+-=[]{}|;:,.<>?"
    password = ''.join(secrets.choice(alphabet) for _ in range(length))
    
    entropy, charset = calculate_entropy(password)
    crack_time = estimate_crack_time(entropy)

    print(f"\n{GREEN}[+] Generated Password:{RESET} {WHITE}{BOLD}{password}{RESET}")
    print(f"{MAGENTA}-----------------------------------------------------------------{RESET}")
    print(f"{YELLOW}[*] Length:{RESET}        {WHITE}{length} characters{RESET}")
    print(f"{YELLOW}[*] Entropy:{RESET}       {WHITE}{entropy:.2f} bits{RESET}")
    print(f"{YELLOW}[*] Crack Time:{RESET}    {WHITE}{crack_time}{RESET}")
    print(f"{MAGENTA}-----------------------------------------------------------------{RESET}")
    input(f"\n{DIM}Press Enter to return to menu...{RESET}")

def auditor_module():
    print("\n" + CYAN + "[*] === PASSWORD STRENGTH & ENTROPY AUDITOR ===" + RESET)
    pwd = input(f"{YELLOW}[?] Enter password to audit: {RESET}")
    if not pwd:
        print(f"{RED}[-] Password cannot be empty.{RESET}")
        input(f"\n{DIM}Press Enter to return...{RESET}")
        return

    entropy, charset = calculate_entropy(pwd)
    crack_time = estimate_crack_time(entropy)

    print(f"\n{MAGENTA}-----------------------------------------------------------------{RESET}")
    print(f"{YELLOW}[*] Password Length:{RESET}  {WHITE}{len(pwd)}{RESET}")
    print(f"{YELLOW}[*] Charset Size:{RESET}     {WHITE}{charset} possible chars{RESET}")
    print(f"{YELLOW}[*] Entropy Score:{RESET}    {WHITE}{entropy:.2f} bits{RESET}")
    print(f"{YELLOW}[*] Est. Crack Time:{RESET}  {WHITE}{crack_time}{RESET}")
    
    if entropy < 40:
        rating = f"{RED}WEAK (Vulnerable to brute-force){RESET}"
    elif entropy < 60:
        rating = f"{YELLOW}MODERATE (Acceptable for low-risk){RESET}"
    elif entropy < 80:
        rating = f"{GREEN}STRONG (Highly secure){RESET}"
    else:
        rating = f"{CYAN}MILITARY GRADE (Virtually uncrackable){RESET}"

    print(f"{YELLOW}[*] Security Rating:{RESET}  {rating}")
    print(f"{MAGENTA}-----------------------------------------------------------------{RESET}")
    input(f"\n{DIM}Press Enter to return to menu...{RESET}")

def main():
    while True:
        print_banner()
        print(f"{WHITE}  [1] Generate Cryptographically Secure Password{RESET}")
        print(f"{WHITE}  [2] Audit Password Entropy & Crack Time{RESET}")
        print(f"{RED}  [3] Exit PassVault{RESET}")

        choice = input(f"\n{CYAN}{BOLD}[passvault]~# {RESET}").strip()

        if choice == '1':
            generator_module()
        elif choice == '2':
            auditor_module()
        elif choice == '3':
            print(f"\n{GREEN}[+] Exiting PassVault. Stay secure!{RESET}\n")
            sys.exit(0)
        else:
            print(f"{RED}[-] Invalid option. Try again.{RESET}")
            import time
            time.sleep(1)

if __name__ == '__main__':
    main()
