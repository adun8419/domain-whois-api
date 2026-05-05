import requests

# Domain WHOIS Lookup
# Free API key: https://rapidapi.com/adunaev8419/api/domain-whois-lookup1

API_KEY = "YOUR_RAPIDAPI_KEY"
BASE_URL = "https://domain-whois-lookup1.p.rapidapi.com"
headers = {"X-RapidAPI-Key": API_KEY, "Content-Type": "application/json"}

def whois_lookup(domain):
    r = requests.post(f"{BASE_URL}/whois", json={"domain": domain}, headers=headers)
    return r.json()

def check_availability(domain):
    r = requests.post(f"{BASE_URL}/availability", json={"domain": domain}, headers=headers)
    return r.json()

if __name__ == "__main__":
    print(whois_lookup("google.com"))
    print(check_availability("mycooldomain12345.com"))