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


def test_numeric_validation(tmp_path):
    csv_content = (
        "Transaction ID,Item,Quantity,Price Per Unit,Total Spent,"
        "Payment Method,Location,Transaction Date\n"
        "1,Coffee,2,5.0,10.0,Cash,Hyderabad,2026-01-01\n"
        "2,Tea,abc,3.0,6.0,Cash,Hyderabad,2026-01-02\n"
    )

    test_file = tmp_path / "numeric_test.csv"
    test_file.write_text(csv_content)

    report = check_data_quality(test_file)

    assert any(
        issue["issue"] == "Invalid numeric value"
        and issue["column_name"] == "Quantity"
        for issue in report["issues"]
    )

def test_numeric_business_rules(tmp_path):
    csv_content = (
        "Transaction ID,Item,Quantity,Price Per Unit,Total Spent,"
        "Payment Method,Location,Transaction Date\n"
        "1,Coffee,0,5.0,0.0,Cash,Hyderabad,2026-01-01\n"
        "2,Tea,1.5,3.0,4.5,Cash,Hyderabad,2026-01-02\n"
        "3,Juice,2,-5.0,-10.0,Cash,Hyderabad,2026-01-03\n"
        "4,Cake,2,5.0,15.0,Cash,Hyderabad,2026-01-04\n"
    )

    test_file = tmp_path / "business_rules_test.csv"
    test_file.write_text(csv_content)

    report = check_data_quality(test_file)

    issue_types = {
        issue["issue"]
        for issue in report["issues"]
    }

    assert "Invalid quantity" in issue_types
    assert "Negative price" in issue_types
    assert "Negative total spent" in issue_types
    assert "Total spent mismatch" in issue_types

def test_missing_and_placeholder_numeric_values(tmp_path):
    csv_content = (
        "Transaction ID,Item,Quantity,Price Per Unit,Total Spent,"
        "Payment Method,Location,Transaction Date\n"
        "1,Coffee,,5.0,10.0,Cash,Hyderabad,2026-01-01\n"
        "2,Tea,UNKNOWN,3.0,6.0,Cash,Hyderabad,2026-01-02\n"
        "3,Juice,ERROR,2.0,4.0,Cash,Hyderabad,2026-01-03\n"
    )

    test_file = tmp_path / "missing_numeric_test.csv"
    test_file.write_text(csv_content)

    report = check_data_quality(test_file)

    quantity_issues = [
        issue
        for issue in report["issues"]
        if issue["column_name"] == "Quantity"
    ]

    assert any(
        issue["issue"] == "Missing value"
        for issue in quantity_issues
    )

    assert sum(
        issue["issue"] == "Placeholder value"
        for issue in quantity_issues
    ) == 2

    assert not any(
        issue["issue"] == "Invalid numeric value"
        for issue in quantity_issues
    )

def test_invalid_transaction_dates(tmp_path):
    csv_content = (
        "Transaction ID,Item,Quantity,Price Per Unit,Total Spent,"
        "Payment Method,Location,Transaction Date\n"
        "1,Coffee,2,5.0,10.0,Cash,Hyderabad,2026-01-15\n"
        "2,Tea,1,3.0,3.0,Cash,Hyderabad,invalid-date\n"
        "3,Juice,2,2.0,4.0,Cash,Hyderabad,2026-02-30\n"
    )

    test_file = tmp_path / "date_test.csv"
    test_file.write_text(csv_content)

    report = check_data_quality(test_file)

    date_issues = [
        issue
        for issue in report["issues"]
        if issue["column_name"] == "Transaction Date"
    ]

    assert len(date_issues) == 2
    assert all(
        issue["issue"] == "Invalid date"
        for issue in date_issues
    )

def test_missing_and_placeholder_dates(tmp_path):
    csv_content = (
        "Transaction ID,Item,Quantity,Price Per Unit,Total Spent,"
        "Payment Method,Location,Transaction Date\n"
        "1,Coffee,2,5.0,10.0,Cash,Hyderabad,\n"
        "2,Tea,1,3.0,3.0,Cash,Hyderabad,UNKNOWN\n"
        "3,Juice,2,2.0,4.0,Cash,Hyderabad,ERROR\n"
    )

    test_file = tmp_path / "missing_dates_test.csv"
    test_file.write_text(csv_content)

    report = check_data_quality(test_file)

    date_issues = [
        issue
        for issue in report["issues"]
        if issue["column_name"] == "Transaction Date"
    ]

    assert sum(
        issue["issue"] == "Missing value"
        for issue in date_issues
    ) == 1

    assert sum(
        issue["issue"] == "Placeholder value"
        for issue in date_issues
    ) == 2

    assert not any(
        issue["issue"] == "Invalid date"
        for issue in date_issues
    )
    