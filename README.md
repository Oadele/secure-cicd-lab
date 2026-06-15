# Secure CI/CD Lab: Container Security, Pipeline Security, SAST and DAST

This is a tiny Flask app designed for hands-on SDLC + CI/CD practice.

## What you will practice

1. Code and unit test a tiny web app.
2. Run SAST with Semgrep.
3. Run dependency scanning with pip-audit.
4. Scan for hardcoded secrets with Gitleaks.
5. Build a Docker image.
6. Apply container hardening basics: non-root user, read-only filesystem, dropped capabilities.
7. Scan the container image with Trivy.
8. Run a simulated deployment locally.
9. Run DAST with OWASP ZAP baseline.
10. Fix a vulnerability and rerun the pipeline.

## Local quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt -r requirements-dev.txt
pytest -q
semgrep scan --config .semgrep --error .
pip-audit -r requirements.txt
```

The first Semgrep run should fail because `app.py` intentionally reflects user input in an HTML f-string.

To fix it:

```bash
cp app_fixed.py app.py
pytest -q
semgrep scan --config .semgrep --error .
```

## Run in Docker

```bash
docker build -t secure-cicd-lab:local .
docker run --rm -p 5000:5000 secure-cicd-lab:local
```

Open http://127.0.0.1:5000

## Run with hardened Docker Compose settings

```bash
docker compose up --build
```

## Run ZAP baseline locally

Keep the app running, then in a second terminal:

```bash
docker run --network host -v $(pwd):/zap/wrk/:rw ghcr.io/zaproxy/zaproxy:stable \
  zap-baseline.py -t http://127.0.0.1:5000 -r zap_report.html -w zap_report.md -I
```

On Docker Desktop for Windows/macOS, replace `--network host` with this target:

```bash
docker run -v ${PWD}:/zap/wrk/:rw ghcr.io/zaproxy/zaproxy:stable \
  zap-baseline.py -t http://host.docker.internal:5000 -r zap_report.html -w zap_report.md -I
```

## GitHub Actions

Push this folder to a GitHub repository. The workflow is at:

`.github/workflows/secure-ci-cd.yml`

It runs:

- Unit tests
- Semgrep SAST
- pip-audit dependency scan
- Gitleaks secret scan
- Hadolint Dockerfile linting
- Docker build
- Trivy image vulnerability scan
- Simulated container deployment
- OWASP ZAP baseline DAST

For real enterprise use, pin third-party actions to full commit SHAs instead of version tags.
