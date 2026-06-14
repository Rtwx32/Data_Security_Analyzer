"""Download the NSL-KDD dataset into ./data (run once)."""

import os
import urllib.request

BASE = "https://raw.githubusercontent.com/defcom17/NSL_KDD/master/"
FILES = ["KDDTrain+.txt", "KDDTest+.txt"]


def main():
    os.makedirs("data", exist_ok=True)
    for name in FILES:
        dest = os.path.join("data", name)
        if os.path.exists(dest):
            print(f"{name} already present, skipping")
            continue
        print(f"Downloading {name} ...")
        urllib.request.urlretrieve(BASE + name, dest)
        print(f"  saved to {dest}")


if __name__ == "__main__":
    main()
