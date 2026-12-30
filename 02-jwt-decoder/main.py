import base64
import json

SAMPLE_JWT = (
    "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9."
    "eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IklraHdhbnVsIEZhaG15Iiwicm9sZSI6InN0dWRlbnQiLCJpYXQiOjE3MDAwMDAwMDB9."
    "SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"
)


def decode_part(part: str) -> dict:
    # Base64URL sering menghilangkan tanda '=' di akhir, jadi kita lengkapi dulu
    padding = "=" * (-len(part) % 4)
    decoded_bytes = base64.urlsafe_b64decode(part + padding)
    return json.loads(decoded_bytes.decode("utf-8"))


def decode_jwt(token: str) -> None:
    parts = token.strip().split(".")
    if len(parts) != 3:
        print("Format JWT tidak valid (harus terdiri dari 3 bagian dipisah titik).")
        return

    header = decode_part(parts[0])
    payload = decode_part(parts[1])

    print("\n=== HEADER ===")
    print(json.dumps(header, indent=2))
    print("\n=== PAYLOAD ===")
    print(json.dumps(payload, indent=2))
    print("\n=== SIGNATURE (raw) ===")
    print(parts[2])
    print("\nCatatan: Decoder ini hanya membaca isi, bukan memverifikasi keaslian signature.")


if __name__ == "__main__":
    raw = input("Tempel JWT (kosongkan lalu Enter untuk pakai contoh): ").strip()
    token = raw if raw else SAMPLE_JWT
    decode_jwt(token)