# Cloud Project

Short description
-----------------

This repository contains a small Python application with Docker and CI configuration. It includes:

- `app.py` — the application entrypoint
- `requirements.txt` — Python dependencies
- `docker-compose.yml` — multi-container orchestration
- `Dockerfile.dockerfile` — Docker image build file
- `Jenkinsfile.groovy` — CI pipeline definition

Quickstart
----------

Prerequisites:

- Python 3.10+ (recommended)
- Docker and Docker Compose (for container runs)

Local (virtualenv) install:

1. Create and activate a virtual environment:

   python -m venv .venv
   .venv\Scripts\activate

2. Install dependencies:

   pip install -r requirements.txt

3. Run the app:

   python app.py

Docker (recommended):

1. Build and run with Docker Compose:

   docker-compose up --build

Notes on CI/CD
--------------

- The `Jenkinsfile.groovy` contains the pipeline used for building and deploying the project. Adjust credentials and agent labels to match your Jenkins environment.
- The `Dockerfile.dockerfile` is the image definition used by `docker-compose.yml`.

Environment
-----------

Add any environment variables required by `app.py` to a `.env` file or define them in your container orchestrator. Example:

- `PORT=8000`
- `ENV=development`

Testing & Development
---------------------

- Add unit tests under a `tests/` folder and run with `pytest` (not included by default).

Maintainers
-----------

If you need changes to this README or the project setup, open an issue or submit a PR.
