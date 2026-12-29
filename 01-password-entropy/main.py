import getpass
import math
import string


def calculate_entropy(password: str) -> float:
    if not password:
        return 0.0

    pool = 0
    if any(c in string.ascii_lowercase for c in password):
        pool += 26
    if any(c in string.ascii_uppercase for c in password):
        pool += 26
    if any(c in string.digits for c in password):
        pool += 10
    if any(c not in string.ascii_letters + string.digits for c in password):
        pool += 32

    return len(password) * math.log2(pool)


def classify_strength(entropy: float) -> str:
    if entropy < 28:
        return "Very Weak"
    if entropy < 36:
        return "Weak"
    if entropy < 60:
        return "Fair"
    if entropy < 128:
        return "Strong"
    return "Very Strong"


def estimate_crack_time(entropy: float, guesses_per_sec: float = 1e10) -> str:
    if entropy == 0:
        return "Instant"
    if entropy > 100:
        return "Millions+ years"

    seconds = (2 ** entropy) / guesses_per_sec

    if seconds < 1:
        return "< 1 second"
    if seconds < 60:
        return f"{seconds:.1f} seconds"
    if seconds < 3600:
        return f"{seconds / 60:.1f} minutes"
    if seconds < 86400:
        return f"{seconds / 3600:.1f} hours"

    years = seconds / 31_536_000
    if years < 1:
        return f"{seconds / 86400:.1f} days"
    if years >= 1_000_000:
        return "Millions+ years"
    return f"{years:,.1f} years"


if __name__ == "__main__":
    pwd = getpass.getpass("Password: ")
    entropy = calculate_entropy(pwd)
    print(f"Length   : {len(pwd)}")
    print(f"Entropy  : {entropy:.2f} bits")
    print(f"Strength : {classify_strength(entropy)}")
    print(f"Crack est: {estimate_crack_time(entropy)}")