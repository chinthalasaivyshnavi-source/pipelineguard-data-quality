from app.database import get_connection


# Save a quality report in PostgreSQL.
# Defaults preserve compatibility with the existing orders.csv scanner.
def save_quality_report(
    report,
    source_file="data/orders.csv",
    pipeline_name="Orders CSV Quality Check",
):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO pipeline_runs
                (
                    pipeline_name,
                    source_file,
                    total_records,
                    issue_count,
                    status,
                    completed_at
                )
                VALUES (%s, %s, %s, %s, %s, CURRENT_TIMESTAMP)
                RETURNING run_id
                """,
                (
                    pipeline_name,
                    source_file,
                    report["total_records"],
                    report["total_issues"],
                    "completed",
                ),
            )

            run_id = cursor.fetchone()[0]

            # Save each detected issue, including optional dataset-specific details.
            for issue in report["issues"]:
                issue_details = issue.get("details")
                if issue_details is None:
                    issue_details = issue["issue"]

                cursor.execute(
                    """
                    INSERT INTO data_quality_issues
                    (
                        run_id,
                        source_row,
                        issue_type,
                        order_id,
                        column_name,
                        issue_details
                    )
                    VALUES (%s, %s, %s, %s, %s, %s)
                    """,
                    (
                        run_id,
                        issue["row"],
                        issue["issue"],
                        issue.get("order_id"),
                        issue.get("column_name"),
                        str(issue_details),
                    ),
                )

    return run_id


# Retrieve the latest 10 pipeline executions.
def get_pipeline_runs():
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT
                    run_id,
                    pipeline_name,
                    source_file,
                    total_records,
                    issue_count,
                    status,
                    started_at,
                    completed_at
                FROM pipeline_runs
                ORDER BY run_id DESC
                LIMIT 10
                """
            )
            rows = cursor.fetchall()

    runs = []

    for row in rows:
        runs.append(
            {
                "run_id": row[0],
                "pipeline_name": row[1],
                "source_file": row[2],
                "total_records": row[3],
                "issue_count": row[4],
                "status": row[5],
                "started_at": row[6].isoformat() if row[6] else None,
                "completed_at": row[7].isoformat() if row[7] else None,
            }
        )

    return runs


# Retrieve individual issues for a specific pipeline run.
def get_run_issues(run_id):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT
                    issue_id,
                    run_id,
                    source_row,
                    issue_type,
                    order_id,
                    column_name,
                    issue_details,
                    detected_at
                FROM data_quality_issues
                WHERE run_id = %s
                ORDER BY source_row, issue_id
                """,
                (run_id,),
            )
            rows = cursor.fetchall()

    issues = []

    for row in rows:
        issues.append(
            {
                "issue_id": row[0],
                "run_id": row[1],
                "source_row": row[2],
                "issue_type": row[3],
                "order_id": row[4],
                "column_name": row[5],
                "issue_details": row[6],
                "detected_at": row[7].isoformat() if row[7] else None,
            }
        )

    return issues
