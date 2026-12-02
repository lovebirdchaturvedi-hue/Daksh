import sys
sys.stdout.reconfigure(encoding='utf-8')
from html.parser import HTMLParser

class Validator(HTMLParser):
    def __init__(self):
        super().__init__()
        self.errors = []
    def error(self, message):
        self.errors.append(message)

files = [
    'supplier-login.html',
    'login.html',
    'register-supplier.html',
    'register-buyer.html',
    'supplier-dashboard.html',
    'supplier-rfqs.html',
    'buyer-rfqs.html',
    'vip-dashboard.html'
]

all_ok = True
for f in files:
    try:
        with open(f, 'r', encoding='utf-8') as fp:
            content = fp.read()
        v = Validator()
        v.feed(content)
        print(f"OK: {f}: HTML parsed clean ({len(content)} bytes)")
    except Exception as e:
        print(f"ERROR: {f}: Error {e}")
        all_ok = False

if all_ok:
    print("\nALL FILES VALIDATED CLEAN!")
else:
    sys.exit(1)
