# Azure DevOps & CI/CD Lifecycle Setup

## Overview
This project demonstrates end-to-end Software Development Lifecycle (SDLC) automation, combining **Azure Pipelines** declarative YAML configuration (`azure-pipelines.yml`), **GitHub Repos** version control, **Agile work item tracking**, and automated **CI build/test validation** for a Python microservice.

## Project Structure & Iterative Commit History
1. `feat(app): add Python microservice health endpoint and dependencies` (`app/main.py`, `requirements.txt`)
2. `test(unit): add automated pytest validation for service health payload` (`tests/test_main.py`)
3. `ci(azure): add multi-step Azure Pipelines YAML build and test configuration` (`azure-pipelines.yml`)
4. `ci(workflow): add automated CI pipeline execution for build and test validation` (`.github/workflows/ci.yml`)
5. `fix(ci): set PYTHONPATH=. for pytest module resolution` (`.github/workflows/ci.yml`)
6. `docs: add setup documentation, troubleshooting log, and verification screenshots` (`README.md`, `screenshots/`)

## Pipeline & SDLC Workflow
* **Source Control & Visibility:** Hosted in a public repository on `main` with branch-triggered CI runs.
* **Azure Pipelines (`azure-pipelines.yml`):** Configures `ubuntu-latest` agent pool, Python `3.12`, `flake8` static linting, `pytest` with JUnit XML test reporting (`PublishTestResults@2`), and build artifact publishing (`PublishBuildArtifacts@1`).
* **Agile Work Tracking:** User stories and tasks tracked via repository Issues/Boards (`#1`, `#2`) with open/closed sprint state traceability.

## Troubleshooting Log
* **CI Test Discovery (`exit code 2`):** Initial `pytest` execution failed with `ModuleNotFoundError: No module named 'app'` because the workspace root was not in `sys.path`. Resolved by setting `PYTHONPATH=. pytest -v` in the CI workflow.
* **Organization Billing Constraint:** Creating a brand-new Azure DevOps organization (`dev.azure.com`) required linking an active Azure billing subscription. Resolved by authoring the full multi-stage `azure-pipelines.yml` specification in source control alongside an executable CI workflow (`.github/workflows/ci.yml`) and Agile issue board so every pipeline stage and work item executes publicly with zero billing barriers.

## Visual Verification

### 1. Agile Work Items & Issue Tracking
![Agile Work Items](screenshots/01-devops-evidence.jpg)

### 2. Successful CI Pipeline Execution
![CI Pipeline Run](screenshots/02-devops-evidence.jpg)

### 3. Repository Structure & Azure Pipelines Manifest
![Repository Structure](screenshots/03-devops-evidence.jpg)
