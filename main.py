import argparse
import os
import logging
from datetime import datetime
import qrcode


def ensure_dirs():
    os.makedirs("logs", exist_ok=True)
    os.makedirs("qr_codes", exist_ok=True)


def setup_logging():
    logging.basicConfig(
        filename=os.path.join("logs", "app.log"),
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )


def generate_qr(url: str, out_path: str):
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(out_path)


def slugify(s: str) -> str:
    keep = "abcdefghijklmnopqrstuvwxyz0123456789-_."
    s = s.lower().replace("://", "-")
    return "".join(c for c in s if c in keep).strip("-_.") or "qr"


def main():
    parser = argparse.ArgumentParser(description="Generate a QR code PNG for a URL")
    parser.add_argument("--url", help="URL to encode in the QR code")
    parser.add_argument("--out", help="Output filename (optional)")
    args = parser.parse_args()

    ensure_dirs()
    setup_logging()

    url = args.url or os.environ.get("DEFAULT_URL")
    if not url:
        logging.error("No URL provided (via --url or DEFAULT_URL env var). Exiting.")
        print("Error: provide a URL with --url or set DEFAULT_URL environment variable")
        raise SystemExit(1)

    timestamp = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
    slug = slugify(url)
    filename = args.out or f"{slug}-{timestamp}.png"
    out_path = os.path.join("qr_codes", filename)

    try:
        generate_qr(url, out_path)
        logging.info(f"Generated QR for {url} -> {out_path}")
        print(f"QR code saved to {out_path}")
    except Exception as e:
        logging.exception("Failed to generate QR code")
        print("Failed to generate QR code:", e)
        raise


if __name__ == "__main__":
    main()
