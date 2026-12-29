import truststore
truststore.inject_into_ssl()
import urllib.request
from urllib.error import HTTPError, URLError

HEADERS = {
    "Strict-Transport-Security": "Tells the browser to use HTTPS only",
    "Content-Security-Policy": "Limits where scripts can load from (reduces XSS)",
    "X-Frame-Options": "Stops other sites framing the page (clickjacking)",
    "X-Content-Type-Options": "Stops the browser guessing file types",
    "Referrer-Policy": "Controls what address details are shared",
}

url = input("Enter website (e.g. github.com): ").strip()
if not url.startswith("http"):
    url = "https://" + url

try:
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    response = urllib.request.urlopen(request, timeout=10)
except urllib.error.HTTPError as error:
    response = error   # error pages have headers too
    print("Note: the site returned status", error.code)
except (URLError, TimeoutError, ValueError) as error:
    print("Could not connect:", error)
    raise SystemExit

found = 0
print(f"\nResults for {url}\n")

for name, purpose in HEADERS.items():
    if response.headers.get(name):
        print("PRESENT -", name)
        found += 1
    else:
        print("MISSING -", name, f"({purpose})")

print(f"\nScore: {found}/{len(HEADERS)}")