from app.database_operations import get_pipeline_runs, get_run_issues


def test_get_run_issues():

    # Retrieve previous pipeline executions
    runs = get_pipeline_runs()

    assert len(runs) > 0

    # Select the latest pipeline execution
    latest_run_id = runs[0]["run_id"]

    # Retrieve issues belonging to that execution
    issues = get_run_issues(latest_run_id)

    # Verify the retrieved issues
    assert len(issues) == 4

    issue_types = {
        issue["issue_type"]
        for issue in issues
    }

    assert issue_types == {
        "Missing customer ID",
        "Duplicate order ID",
        "Negative order amount",
        "Unrecognized order status"
    }

    # Verify every issue belongs to the selected run
    assert all(
        issue["run_id"] == latest_run_id
        for issue in issues
    )