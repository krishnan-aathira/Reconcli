import dns.resolver

SUBDOMAINS = ["www", "mail", "ftp", "test", "dev"]

def find_subdomains(domain):
    found = []
    for sub in SUBDOMAINS:
        try:
            full_domain = f"{sub}.{domain}"
            dns.resolver.resolve(full_domain, 'A')
            found.append(full_domain)
        except:
            pass
    return found
