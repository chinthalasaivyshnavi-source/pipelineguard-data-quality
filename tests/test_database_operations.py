from app.database import get_connection
from app.database_operations import save_quality_report
from app.quality_checks import check_data_quality


def test_save_quality_report():

    # Generate a data-quality report
    report = check_data_quality()

    # Save the report in PostgreSQL
    run_id = save_quality_report(report)

    # Verify the pipeline run
    with get_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute(
                """
                SELECT total_records, issue_count
                FROM pipeline_runs
                WHERE run_id = %s
                """,
                (run_id,)
            )

            run_result = cursor.fetchone()

            # Count the saved issues
            cursor.execute(
                """
                SELECT COUNT(*)
                FROM data_quality_issues
                WHERE run_id = %s
                """,
                (run_id,)
            )

            saved_issue_count = cursor.fetchone()[0]

    assert run_result[0] == 10
    assert run_result[1] == 4
    assert saved_issue_count == 4