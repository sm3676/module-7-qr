# QR Code Generator

Simple CLI application to generate a PNG QR code for a given URL.

Quick start

1. Build locally:

```bash
docker build -t qr-code-generator-app .
```

2. Run locally (example):

```bash
docker run --rm -v $(pwd)/qr_codes:/app/qr_codes qr-code-generator-app --url https://www.example.com
```

3. To push image from CI, configure `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN` secrets in GitHub and push to `main`.

Files added
- `main.py` - CLI QR generator
- `requirements.txt` - Python dependencies
- `Dockerfile` - Docker build recipe
- `.github/workflows/docker-image.yml` - CI workflow to build & push
- `README.md` - this file
