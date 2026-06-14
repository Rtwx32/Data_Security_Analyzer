import math

CHARSET_SIZES = {"lower": 26, "upper": 26, "digits": 10, "symbols": 32}


def charset_pool(text):
    pool = 0
    if any(c.islower() for c in text):
        pool += CHARSET_SIZES["lower"]
    if any(c.isupper() for c in text):
        pool += CHARSET_SIZES["upper"]
    if any(c.isdigit() for c in text):
        pool += CHARSET_SIZES["digits"]
    if any(not c.isalnum() for c in text):
        pool += CHARSET_SIZES["symbols"]
    return pool


def estimate_strength(text):
    pool = charset_pool(text)
    if pool == 0 or not text:
        return 0.0, "Invalid"
    bits = len(text) * math.log2(pool)
    if bits < 50:
        label = "Weak"
    elif bits < 80:
        label = "Moderate"
    else:
        label = "Strong"
    return bits, label


if __name__ == "__main__":
    samples = ["123456", "Yasser2026", "Y@ss3r$Talal!99"]
    for sample in samples:
        bits, label = estimate_strength(sample)
        print(f"{sample:<16} {bits:6.2f} bits  {label}")
