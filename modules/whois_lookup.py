import whois

def whois_lookup(domain):
    try:
        data = whois.whois(domain)
        return data
    except Exception as e:
        return f"Error: {e}"
