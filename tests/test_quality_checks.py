from app.quality_checks import check_data_quality


def test_total_records():
    report = check_data_quality()
    assert report["total_records"] == 10


def test_total_issues():
    report = check_data_quality()
    assert report["total_issues"] == 4


def test_expected_issue_types():
    report = check_data_quality()

    issue_types = {
        issue["issue"]
        for issue in report["issues"]
    }

    assert issue_types == {
        "Missing customer ID",
        "Duplicate order ID",
        "Negative order amount",
        "Unrecognized order status",
    }