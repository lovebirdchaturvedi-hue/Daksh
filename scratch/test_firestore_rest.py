import urllib.request, json

# Test Firestore REST query on apd-globaltrade-prod
url = "https://firestore.googleapis.com/v1/projects/apd-globaltrade-prod/databases/(default)/documents/suppliers?pageSize=10"
try:
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode())
        docs = data.get("documents", [])
        print(f"apd-globaltrade-prod query success! Returned {len(docs)} documents.")
        for d in docs[:3]:
            fields = d.get("fields", {})
            email = fields.get("email", {}).get("stringValue", "no-email")
            comp = fields.get("companyName", {}).get("stringValue", "no-comp")
            print(f"  Doc: {comp} ({email})")
except urllib.error.HTTPError as e:
    print(f"apd-globaltrade-prod HTTP Error {e.code}: {e.read().decode()[:300]}")
except Exception as e:
    print(f"apd-globaltrade-prod Error: {e}")

print("---")

# Test Firestore REST query on apd-global-trade-2026
url2 = "https://firestore.googleapis.com/v1/projects/apd-global-trade-2026/databases/(default)/documents/suppliers?pageSize=10"
try:
    req = urllib.request.Request(url2)
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode())
        docs = data.get("documents", [])
        print(f"apd-global-trade-2026 query success! Returned {len(docs)} documents.")
        for d in docs[:3]:
            fields = d.get("fields", {})
            email = fields.get("email", {}).get("stringValue", "no-email")
            comp = fields.get("companyName", {}).get("stringValue", "no-comp")
            print(f"  Doc: {comp} ({email})")
except urllib.error.HTTPError as e:
    print(f"apd-global-trade-2026 HTTP Error {e.code}: {e.read().decode()[:300]}")
except Exception as e:
    print(f"apd-global-trade-2026 Error: {e}")
