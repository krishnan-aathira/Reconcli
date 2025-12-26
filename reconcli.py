import argparse
from modules.whois_lookup import whois_lookup
from modules.ip_lookup import ip_lookup
from modules.subdomain_enum import find_subdomains
from modules.virustotal import vt_domain_report

parser = argparse.ArgumentParser(description="ReconCLI - Information Gathering Tool")

parser.add_argument("-d", "--domain", help="Target domain", required=True)
parser.add_argument("--whois", action="store_true", help="Perform WHOIS lookup")
parser.add_argument("--ip", action="store_true", help="Get IP address")
parser.add_argument("--subdomains", action="store_true", help="Find subdomains")
parser.add_argument("--vt", action="store_true", help="VirusTotal domain report")

args = parser.parse_args()
domain = args.domain

if args.whois:
    print("\n[+] WHOIS Information")
    print(whois_lookup(domain))

if args.ip:
    print("\n[+] IP Address")
    print(ip_lookup(domain))

if args.subdomains:
    print("\n[+] Subdomains Found")
    subs = find_subdomains(domain)
    for s in subs:
        print(s)

if args.vt:
    print("\n[+] VirusTotal Analysis")
    print(vt_domain_report(domain))
