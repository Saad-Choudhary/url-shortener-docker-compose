import urllib.request
import sys

try:
    urllib.request.urlopen(
        "http://127.0.0.1:8000/",
        timeout=5
    )

    print("healthy")

    sys.exit(0)

except Exception as e:

    print(e)

    sys.exit(1)