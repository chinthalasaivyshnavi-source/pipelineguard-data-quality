# PipelineGuard AI

### Intelligent Data Quality Monitoring and Pipeline Investigation Platform

## Project Overview

PipelineGuard AI is a Python-based data quality monitoring and pipeline investigation platform built using FastAPI and PostgreSQL.

The application allows users to upload CSV datasets, execute automated data quality checks, identify data inconsistencies and store validation results for future reference.

It provides an interactive dashboard to monitor pipeline executions, review detected data quality issues and investigate historical scan results.

The platform is designed for further development with AI-assisted investigation capabilities, including Large Language Models (LLMs) and Retrieval-Augmented Generation (RAG), to support evidence-based root cause analysis.

## Problem Statement

Data quality plays an important role in reliable data processing. However, CSV datasets often contain issues such as missing values, duplicate records, invalid numerical values and inconsistent date formats.

Identifying these issues manually becomes time-consuming as dataset sizes increase. It also becomes difficult to maintain records of previous validation results and investigate recurring data quality problems.

PipelineGuard AI addresses these challenges by automating CSV data validation, identifying data inconsistencies and storing detected issues and pipeline execution details in PostgreSQL.

The planned AI-assisted investigation capabilities will further support root cause analysis by using historical incident information and relevant troubleshooting knowledge.

## Project Objectives

The primary objectives of PipelineGuard AI are:

1. Automate data quality validation for uploaded CSV datasets.
2. Identify missing values, placeholder values and duplicate records.
3. Validate numerical values, date formats and dataset-specific business rules.
4. Detect and record data quality issues with source row numbers and column details.
5. Store pipeline execution records and validation results in PostgreSQL.
6. Maintain historical pipeline execution records for future reference.
7. Provide an interactive dashboard to monitor pipeline activities and investigate detected issues.
8. Extend the platform with AI-assisted root cause investigation and Retrieval-Augmented Generation (RAG).

## Key Features

### 1. CSV File Upload
- Upload CSV datasets through the interactive dashboard.
- Validate file extensions and upload sizes.
- Support configurable file size limits.
- Process uploaded datasets for automated data quality validation.

### 2. Automated Data Quality Checks
- Detect missing and empty values.
- Identify placeholder values such as ERROR, UNKNOWN, NULL and N/A.
- Detect duplicate records.
- Validate numerical values and dataset-specific business rules.
- Check positive whole-number quantities.
- Identify negative prices and total amounts.
- Verify calculations between quantity, price and total spent.
- Validate transaction dates using the YYYY-MM-DD format.
- Perform order-specific checks, including duplicate order IDs, missing customer IDs and invalid order statuses.

### 3. Data Quality Issue Tracking
- Record detected issues with source row numbers.
- Identify affected column names.
- Store issue descriptions and associated pipeline run details.
- Retrieve previously detected issues using pipeline run IDs.

### 4. Pipeline Execution Tracking
- Record pipeline execution details.
- Track source filenames and record counts.
- Maintain detected issue counts.
- Store execution statuses and timestamps.
- Retrieve historical pipeline executions.

### 5. Historical Investigation
- Retrieve previous pipeline execution records.
- Review data quality issues from earlier scans.
- Access stored issue details from PostgreSQL.
- Investigate recurring data quality problems using historical records.

### 6. Interactive Dashboard
- Upload and scan CSV datasets.
- View data quality reports.
- Monitor pipeline execution history.
- Explore historical data quality issues.
- Review pipeline monitoring information.
- Access the AI investigation workspace.

## Technology Stack

### Backend
- Python: Core programming language and application logic.
- FastAPI: Builds backend services and REST API endpoints.
- Psycopg: Connects Python with PostgreSQL.

### Database
- PostgreSQL: Stores pipeline execution records and data quality issues.

### Frontend
- HTML: Structures the web dashboard.
- CSS: Styles the dashboard interface.
- JavaScript: Handles dashboard interactions and API communication.

### Testing and Version Control
- Pytest: Tests application functionality and data validation.
- Git: Tracks source code changes and versions.
- GitHub: Hosts the project repository.

## Development Environment
- Python 3.13.9
- PostgreSQL 18.6
- Visual Studio Code
- Windows

## System Architecture

PipelineGuard AI follows a three-layer architecture consisting of the frontend, backend and database layers.

### 1. Frontend Layer
- Developed using HTML, CSS and JavaScript.
- Provides an interactive dashboard.
- Allows users to upload CSV files and view data quality reports.
- Displays pipeline execution history and detected issues.

### 2. Backend Layer
- Developed using Python and FastAPI.
- Handles API requests and CSV file uploads.
- Executes data quality validation rules.
- Processes scan results and communicates with PostgreSQL.

### 3. Database Layer
- Uses PostgreSQL for persistent data storage.
- Stores pipeline execution records.
- Maintains detected data quality issues.
- Supports retrieval of historical pipeline information.

### Data Processing Workflow

1. The user uploads a CSV file through the dashboard.
2. FastAPI receives and validates the uploaded file.
3. The data quality engine processes the CSV dataset.
4. Detected issues are collected and organized into a quality report.
5. Pipeline execution details and detected issues are stored in PostgreSQL.
6. The dashboard displays the scan results and historical information.

### Data Processing Workflow

          USER
            |
            v
    +------------------+
    |  FRONTEND LAYER  |
    | HTML, CSS, JS    |
    | Interactive UI   |
    +------------------+
            |
            v
    +------------------+
    |  BACKEND LAYER   |
    |     FastAPI      |
    |                  |
    |   CSV Upload     |
    |       |          |
    |       v          |
    | Data Quality     |
    |    Engine        |
    +------------------+
            |
            v
    +------------------+
    |  DATABASE LAYER  |
    |   PostgreSQL     |
    |                  |
    | Pipeline Runs    |
    | Issue Records    |
    +------------------+
            |
            v
    +------------------+
    |  DASHBOARD       |
    | Scan Results     |
    | History & Issues |
    +------------------+

## Project Structure

```text
pipelineguard-data-quality/
│
├── app/
│   ├── database.py
│   ├── database_operations.py
│   ├── main.py
│   └── quality_checks.py
│
├── data/
│   └── orders.csv
│
├── frontend/
│   └── index.html
│
├── tests/
│   ├── test_database_connection.py
│   ├── test_database_operations.py
│   ├── test_pipeline_history.py
│   ├── test_quality_checks.py
│   └── test_run_issues.py
│
├── .gitignore
├── pipelineguard_sample_employees.csv
├── requirements.txt
└── README.md
```

Note: The `.env` file, `.venv` virtual environment and uploaded CSV files are maintained locally and excluded from Git.

## Installation and Setup

### Prerequisites

Install the following before setting up the project:

- Python 3.13
- PostgreSQL
- Git
- Visual Studio Code (recommended)

### 1. Clone the Repository

 
git clone https://github.com/chinthalasaivyshnavi-source/pipelineguard-data-quality.git
```

Navigate to the project directory:

 
cd pipelineguard-data-quality
```

### 2. Create a Virtual Environment

 
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

 
python -m pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database named:

```text
pipelineguard_db
```

Create a `.env` file in the project root directory.

Add the following configuration:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=pipelineguard_db
DB_USER=postgres
DB_PASSWORD=your_password
MAX_UPLOAD_SIZE_MB=100
```

Replace `your_password` with your PostgreSQL password.

Keep your `.env` file private. Never upload it to GitHub.

### 5. Run the Application

Start the FastAPI development server:

 
python -m uvicorn app.main:app --reload
```

### 6. Access the Application

Dashboard:

```text
http://127.0.0.1:8000/
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```
## API Endpoints

PipelineGuard AI provides REST API endpoints for data quality validation, CSV uploads and pipeline history management.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Loads the interactive dashboard |
| GET | `/health` | Checks application health |
| GET | `/quality` | Runs data quality checks on the default dataset |
| POST | `/scan` | Executes a quality scan and saves the results |
| POST | `/upload-scan` | Uploads and scans a CSV dataset |
| GET | `/history` | Retrieves historical pipeline executions |
| GET | `/history/{run_id}/issues` | Retrieves issues associated with a specific pipeline run |

### API Documentation

Interactive API documentation is available through FastAPI Swagger UI.

```text
http://127.0.0.1:8000/docs
```

## Testing

PipelineGuard AI uses Pytest to verify application functionality and data quality validation rules.

### Running the Tests

Execute the following command from the project root directory:

```bash
python -m pytest -q
```

### Latest Verified Test Results

```text
12 passed in 0.90s
```

### Test Coverage

The test suite covers:

- PostgreSQL database connectivity.
- Database operations.
- Pipeline execution history.
- Historical issue retrieval.
- Missing and placeholder value detection.
- Duplicate record detection.
- Numerical validation.
- Business rule validation.
- Transaction date validation.

Additional test cases will be introduced as the application develops.

## Dataset Testing

PipelineGuard AI was tested using multiple CSV datasets to evaluate its data quality validation capabilities.

### Testing Results

| Dataset | Total Records | Detected Issues |
|---|---:|---:|
| Dirty Cafe Sales | 10,000 | 10,082 |
| Global Superstore | 51,290 | 0 |
| Custom Validation Dataset | 3 | 6 |

### Observations

- Dirty Cafe Sales: Detected missing values and placeholder values across the dataset.
- Global Superstore: No issues were detected by the implemented validation rules.
- Custom Validation Dataset: Detected invalid quantities, negative values, incorrect totals and invalid dates.

These results were obtained during local testing using the implemented data quality validation rules.

## Project Status

**Status: In Development**

### Implemented Features

- CSV file upload and processing.
- Automated data quality validation.
- Missing and placeholder value detection.
- Duplicate record detection.
- Numerical and date validation.
- Dataset-specific business rule validation.
- PostgreSQL database integration.
- Pipeline execution tracking.
- Historical data quality issue retrieval.
- Interactive dashboard.
- Automated testing using Pytest.

### Current Development Focus

The project is being extended towards an AI-assisted data pipeline investigation platform.

Future development will focus on integrating LLMs, historical incident retrieval and RAG-based root cause investigation.
## Future Enhancements

The following enhancements are planned to extend PipelineGuard AI into an intelligent data pipeline investigation platform.

### 1. Generative AI Integration
- Integrate Large Language Models (LLMs) to explain detected data quality issues.
- Generate evidence-based investigation summaries.
- Provide contextual corrective recommendations.

### 2. Retrieval-Augmented Generation (RAG)
- Develop an investigation context retrieval system.
- Generate embeddings for historical incidents and troubleshooting knowledge.
- Integrate vector search using PostgreSQL with pgvector.
- Retrieve relevant historical information to support AI-generated responses.

### 3. AI-Assisted Root Cause Investigation
- Analyze pipeline execution details and detected issues.
- Identify relationships between recurring data quality problems.
- Retrieve similar historical incidents.
- Generate possible root causes and recommended corrective actions.

### 4. Engineering and Deployment Improvements
- Improve pipeline monitoring and observability.
- Expand automated test coverage.
- Introduce Docker-based containerization.
- Explore cloud deployment and CI/CD integration.

**Implementation Note:** Generative AI, embeddings, pgvector, RAG and AI-assisted root cause investigation are planned enhancements. They are not currently implemented.

---

**Project Name:** PipelineGuard AI  
**Project Status:** In Development  
**Domain:** Data Engineering | Data Quality Monitoring | AI-Assisted Investigation