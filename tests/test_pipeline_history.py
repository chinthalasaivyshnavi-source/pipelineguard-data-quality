from app.database_operations import get_pipeline_runs


def test_get_pipeline_runs():

    runs = get_pipeline_runs()

    # Check that the result is a list
    assert isinstance(runs, list)

    # Check that we retrieve a maximum of 10 runs
    assert len(runs) <= 10

    # Check that the latest run appears first
    if runs:
        assert runs[0]["run_id"] >= runs[-1]["run_id"]

    # Check the required information
    if runs:
        assert "pipeline_name" in runs[0]
        assert "total_records" in runs[0]
        assert "issue_count" in runs[0]
        assert "status" in runs[0]