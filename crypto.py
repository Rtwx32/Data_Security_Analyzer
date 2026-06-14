import os
import subprocess

WORDLIST = "/usr/share/wordlists/rockyou.txt"
TEMP_FILE = "temp_hash.txt"


def crack_md5(target_hash, wordlist=WORDLIST):
    with open(TEMP_FILE, "w") as f:
        f.write(target_hash + "\n")

    pot_file = os.path.expanduser("~/.john/john.pot")
    if os.path.exists(pot_file):
        os.remove(pot_file)

    subprocess.run(
        ["john", "--format=Raw-MD5", f"--wordlist={wordlist}", TEMP_FILE],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    result = subprocess.run(
        ["john", "--show", TEMP_FILE], capture_output=True, text=True
    )

    if os.path.exists(TEMP_FILE):
        os.remove(TEMP_FILE)
    return result.stdout


if __name__ == "__main__":
    test_hash = "42f74154ed3d0de3db7de34005d93e79"
    output = crack_md5(test_hash)
    print(output if output.strip() else "No match found in wordlist.")
