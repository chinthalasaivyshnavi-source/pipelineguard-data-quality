import csv
import uuid
from pathlib import Path
import os
from dotenv import load_dotenv

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse

from app.database_operations import (
    save_quality_report,
    get_pipeline_runs,
    get_run_issues,
)
from app.quality_checks import check_data_quality


app = FastAPI(
    title="PipelineGuard AI",
    description="AI-assisted data pipeline investigation platform",
    version="0.1.0",
)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
FRONTEND_FILE = PROJECT_ROOT / "frontend" / "index.html"
UPLOAD_DIR = PROJECT_ROOT / "uploads"
load_dotenv(PROJECT_ROOT / ".env")

MAX_UPLOAD_SIZE_MB = int(os.getenv("MAX_UPLOAD_SIZE_MB", "100"))
MAX_UPLOAD_SIZE = MAX_UPLOAD_SIZE_MB * 1024 * 1024


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(FRONTEND_FILE)


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/quality")
def quality_report():
    return check_data_quality()


# Run the existing sample orders.csv quality scan and save its results.
@app.post("/scan")
def run_quality_scan():
    report = check_data_quality()
    run_id = save_quality_report(report)
    report["run_id"] = run_id
    return report


# Upload a CSV, scan it, and save its quality report in PostgreSQL.
@app.post("/upload-scan")
async def upload_and_scan_csv(file: UploadFile = File(...)):
    supplied_name = (file.filename or "").replace("\\", "/")
    original_filename = supplied_name.rsplit("/", 1)[-1].strip()

    if not original_filename:
        raise HTTPException(status_code=400, detail="Please select a CSV file.")

    if Path(original_filename).suffix.casefold() != ".csv":
        raise HTTPException(
            status_code=400,
            detail="Invalid file type. Please upload a .csv file.",
        )

    try:
        content = await file.read(MAX_UPLOAD_SIZE + 1)
    finally:
        await file.close()

    if len(content) > MAX_UPLOAD_SIZE:
        raise HTTPException(
            status_code=413,
            detail=f"File is too large. Maximum upload size is {MAX_UPLOAD_SIZE_MB} MB.",
        )

    if not content or not content.strip():
        raise HTTPException(status_code=400, detail="The uploaded CSV file is empty.")

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    stored_path = UPLOAD_DIR / f"{uuid.uuid4().hex}.csv"
    stored_path.write_bytes(content)

    try:
        report = check_data_quality(stored_path)
        run_id = save_quality_report(
            report,
            source_file=original_filename,
            pipeline_name="CSV Upload Quality Check",
        )
    except (UnicodeDecodeError, csv.Error, ValueError) as exc:
        stored_path.unlink(missing_ok=True)
        raise HTTPException(
            status_code=400,
            detail=f"The uploaded file is not a valid CSV: {exc}",
        ) from exc
    except Exception:
        # Remove the uploaded file if scanning or database storage fails.
        stored_path.unlink(missing_ok=True)
        raise

    report["run_id"] = run_id
    report["filename"] = original_filename
    report["file_size_bytes"] = len(content)
    return report


# Retrieve previous pipeline executions.
@app.get("/history")
def pipeline_history():
    runs = get_pipeline_runs()
    return {
        "total_runs": len(runs),
        "runs": runs,
    }


# Retrieve issues from a specific historical pipeline run.
@app.get("/history/{run_id}/issues")
def historical_run_issues(run_id: int):
    issues = get_run_issues(run_id)
    return {
        "run_id": run_id,
        "total_issues": len(issues),
        "issues": issues,
    }
