# Financial Data Lake

An end-to-end financial data platform that combines a transactional web application with an analytics-ready data lake. Operational data flows from a React UI and FastAPI backend into PostgreSQL, is exported to an S3 data lake (Bronze → Silver → Gold), transformed with PySpark, orchestrated by Airflow, and surfaced as analytics and reports. The whole system is built, tested, and deployed like a maintainable engineering product: containerized with Docker, provisioned with Terraform, and shipped through GitHub Actions to AWS.

## Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Features](#features)
- [Data Lake Design](#data-lake-design)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Configuration](#configuration)
- [Running the Pipeline](#running-the-pipeline)
- [Testing](#testing)
- [CI/CD](#cicd)
- [Infrastructure](#infrastructure)
- [Observability](#observability)
- [Roadmap](#roadmap)
- [License](#license)

## Overview

The platform contains:

- A **web application** for users to interact with the system (dashboards and admin screens).
- A **REST API** with authentication, authorization, validation, and business logic.
- A **PostgreSQL** database designed for reliable transactional (OLTP) workloads.
- **Background jobs** for slow or asynchronous work.
- A **cloud deployment** using AWS, Docker, and Terraform.
- A **data lake and pipeline** that transform operational data into analytics-ready datasets.
- **Automated tests and CI/CD** so the project behaves like a maintainable engineering product.

## Architecture

```
                   ┌──────────────────────────┐
                   │       React UI           │
                   │ Dashboard / Admin screens│
                   └────────────┬─────────────┘
                                │ HTTPS / REST
                   ┌────────────▼─────────────┐
                   │       FastAPI            │
                   │ Auth / API / Services    │
                   └──────┬───────────┬───────┘
                          │           │
                 ┌────────▼───┐   ┌───▼────────────┐
                 │ PostgreSQL │   │ Redis / Worker │
                 │ OLTP data  │   │ Async jobs     │
                 └──────┬─────┘   └────────────────┘
                        │
                 ┌──────▼──────────────┐
                 │ Ingestion / Export  │
                 └──────┬──────────────┘
                        │
                 ┌──────▼──────────────────────────┐
                 │ S3 Data Lake                    │
                 │ Bronze → Silver → Gold          │
                 └──────┬──────────────────────────┘
                        │
                 ┌──────▼──────────────┐
                 │ PySpark transforms  │
                 │ Data quality checks │
                 └──────┬──────────────┘
                        │
                 ┌──────▼───────────────┐
                 │ Airflow orchestration│
                 └──────┬───────────────┘
                        │
                 ┌──────▼──────────────┐
                 │ Analytics / Reports │
                 └─────────────────────┘

  Delivery: GitHub Actions → Docker image → AWS deployment
  Infrastructure: Terraform | Observability: CloudWatch + logs
```

**Flow summary**

1. Users interact with the **React UI**, which calls the **FastAPI** backend over HTTPS.
2. FastAPI handles auth, validation, and business logic, persisting transactional data in **PostgreSQL**.
3. Slow or asynchronous work is pushed to **Redis** and processed by background **workers**.
4. An **ingestion/export** layer moves operational data from PostgreSQL into the **S3 data lake**.
5. **PySpark** jobs promote data through Bronze → Silver → Gold, applying **data quality checks**.
6. **Airflow** orchestrates and schedules the pipeline end to end.
7. Gold datasets power **analytics and reports**.

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React |
| API | FastAPI (Python) |
| Operational DB | PostgreSQL |
| Queue / Async | Redis + worker processes |
| Data Lake | Amazon S3 (Bronze / Silver / Gold) |
| Processing | PySpark |
| Orchestration | Apache Airflow |
| Containers | Docker |
| IaC | Terraform |
| CI/CD | GitHub Actions |
| Cloud | AWS |
| Observability | CloudWatch + structured logs |

## Features

- **Authentication & authorization** with role-based access (user vs. admin).
- **Input validation** and a service layer separating business logic from API routes.
- **Transactional integrity** with a relational schema built for OLTP workloads.
- **Async job processing** for long-running tasks such as exports and report generation.
- **Medallion data lake** (Bronze → Silver → Gold) on S3.
- **PySpark transformations** with automated **data quality checks**.
- **Airflow DAGs** for scheduled, observable, retryable pipelines.
- **Analytics-ready datasets** and reports for downstream consumption.
- **Automated testing** and **CI/CD** from commit to AWS deployment.
- **Infrastructure as code** for reproducible environments.

## Data Lake Design

| Layer | Purpose | Characteristics |
|---|---|---|
| **Bronze** | Raw landing zone | Data exported from PostgreSQL as-is; immutable, append-only, full history preserved |
| **Silver** | Cleaned & conformed | Deduplicated, type-cast, validated, standardized schemas; data quality checks applied |
| **Gold** | Business-ready | Aggregated, modeled datasets optimized for analytics and reporting |

Data quality checks run between layers (for example null checks, uniqueness, referential integrity, range and schema validation). Records that fail validation are quarantined and reported rather than silently dropped.

## Project Structure

> Adjust folder names to match the repository as it evolves.

```
Financial_Data_Lake/
├── frontend/              # React UI (dashboard + admin screens)
├── backend/               # FastAPI app
│   ├── app/
│   │   ├── api/           # Route handlers
│   │   ├── core/          # Config, security, auth
│   │   ├── models/        # DB models
│   │   ├── schemas/       # Pydantic schemas
│   │   └── services/      # Business logic
│   └── tests/
├── workers/               # Background job workers (Redis)
├── ingestion/             # PostgreSQL → S3 export jobs
├── spark/                 # PySpark transforms + data quality checks
├── airflow/               # DAGs and Airflow config
├── infra/terraform/       # AWS infrastructure as code
├── docker/                # Dockerfiles / compose files
├── .github/workflows/     # CI/CD pipelines
└── README.md
```

## Getting Started

### Prerequisites

- Docker and Docker Compose
- Python 3.10+
- Node.js 18+
- Terraform 1.5+
- An AWS account with credentials configured (for cloud deployment and S3)

### Local setup

```bash
# 1. Clone the repository
git clone https://github.com/Nikilesha/Financial_Data_Lake.git
cd Financial_Data_Lake

# 2. Copy environment variables and fill in values
cp .env.example .env

# 3. Start the stack (API, UI, PostgreSQL, Redis, workers)
docker compose up --build
```

Once running:

| Service | URL |
|---|---|
| React UI | http://localhost:3000 |
| FastAPI | http://localhost:8000 |
| API docs (Swagger) | http://localhost:8000/docs |
| Airflow | http://localhost:8080 |

### Running services individually

```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload

# Frontend
cd frontend
npm install
npm start
```

## Configuration

Configuration is managed through environment variables. Typical settings:

| Variable | Description |
|---|---|
| `DATABASE_URL` | PostgreSQL connection string |
| `REDIS_URL` | Redis connection string |
| `SECRET_KEY` | JWT signing secret |
| `AWS_REGION` | AWS region |
| `S3_BUCKET` | Data lake bucket name |
| `AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY` | AWS credentials (use IAM roles in production) |

Never commit real secrets. Use `.env` locally and AWS Secrets Manager / SSM Parameter Store in deployed environments.

## Running the Pipeline

1. **Ingest / export**: operational data is exported from PostgreSQL to the Bronze layer in S3.
2. **Transform**: PySpark jobs clean and validate data into Silver, then model it into Gold.
3. **Orchestrate**: Airflow DAGs schedule and monitor the full run.
4. **Consume**: query Gold datasets for analytics and reports.

To trigger a run manually from the Airflow UI, enable and trigger the main pipeline DAG, or from the CLI:

```bash
airflow dags trigger financial_data_lake_pipeline
```

## Testing

```bash
# Backend unit and integration tests
cd backend
pytest --cov=app

# Spark transform and data quality tests
cd spark
pytest

# Frontend tests
cd frontend
npm test
```

## CI/CD

GitHub Actions runs on every push and pull request:

1. Lint and format checks
2. Unit and integration tests
3. Docker image build
4. Image push to the container registry
5. Deployment to AWS (on merge to `main`)

## Infrastructure

AWS resources are provisioned with Terraform, including networking, compute for the API and workers, the PostgreSQL database, S3 buckets for the data lake, and IAM roles and policies.

```bash
cd infra/terraform
terraform init
terraform plan
terraform apply
```

## Observability

- **CloudWatch** metrics, alarms, and dashboards
- **Structured application logs** shipped to CloudWatch Logs
- **Airflow task logs** and DAG run history for pipeline monitoring
- **Data quality reports** from each pipeline run

## Roadmap

- [ ] Add query layer over Gold data (Athena or Redshift)
- [ ] Incremental / CDC-based ingestion
- [ ] Data lineage and cataloging (Glue Data Catalog)
- [ ] Row-level access controls on analytics
- [ ] Expanded alerting on pipeline failures and data quality drift

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

## Author

**Nikilesha**: [GitHub](https://github.com/Nikilesha)