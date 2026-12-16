# Digi Hokusai — Backend Server 2 (cloud)

EE 471 Mini Project 4. Django backend running as a Docker container on an Azure Linux VM, with semantic versioning, lint checks and deployment through GitHub Actions.

## Endpoints

| Method | Path | Body (multipart) | Response |
|---|---|---|---|
| POST | `/get/resolution` | `image`: image file | `{"width": W, "height": H}` |
| POST | `/convert/grayscale` | `image`: image file | grayscale PNG image |

## CI/CD

- `CI Linting`: ruff lint, ruff format and pre-commit checks on pull requests to `main`.
- `CI Semantic Versioning`: semantic-release on pushes to `main`; updates `VERSION` and `CHANGELOG.md`.
- `CD Azure VM`: after a successful versioning run, a self-hosted runner on the VM builds the image and restarts the `backend-cloud` container on port 8000.

## Run locally

```bash
docker build -t backend-cloud .
docker run -p 8000:8000 backend-cloud
curl -F image=@photo.png http://localhost:8000/get/resolution
```
