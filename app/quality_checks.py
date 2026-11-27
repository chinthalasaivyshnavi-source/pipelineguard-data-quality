import csv
from pathlib import Path


# Default dataset keeps the existing PipelineGuard workflow working.
DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "orders.csv"
)

VALID_STATUSES = {"PAID", "PENDING", "CANCELLED"}
ORDER_COLUMNS = {"order_id", "customer_id", "amount", "status"}


def _add_issue(
    issues,
    row_number,
    issue_name,
    column_name=None,
    details=None,
    order_id=None,
):
    """Add an issue using the fields expected by the API and database layer."""
    issue = {
        "row": row_number,
        "issue": issue_name,
        "column_name": column_name,
        "details": details or issue_name,
    }

    if order_id is not None:
        issue["order_id"] = order_id

    issues.append(issue)


def _read_csv(file_path):
    """Read a CSV file and validate its header and row structure."""
    path = Path(file_path)

    with path.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        raw_headers = next(reader, None)

        if not raw_headers:
            raise ValueError("The CSV file is empty or has no header row.")

        headers = [header.strip() for header in raw_headers]

        if any(not header for header in headers):
            raise ValueError("The CSV file contains an empty column name.")

        normalized_headers = [header.casefold() for header in headers]
        if len(normalized_headers) != len(set(normalized_headers)):
            raise ValueError("The CSV file contains duplicate column names.")

        records = []
        for row_number, values in enumerate(reader, start=2):
            if len(values) > len(headers):
                raise ValueError(
                    f"CSV row {row_number} has more values than the header."
                )

            # Pad short rows so missing trailing values are checked as empty.
            values = values + [""] * (len(headers) - len(values))
            records.append(dict(zip(headers, values)))

    return headers, records


def _check_order_dataset(headers, records):
    """Run the original order-specific checks when its columns are present."""
    issues = []
    header_lookup = {header.casefold(): header for header in headers}

    order_id_column = header_lookup["order_id"]
    customer_id_column = header_lookup["customer_id"]
    amount_column = header_lookup["amount"]
    status_column = header_lookup["status"]

    seen_order_ids = set()

    for row_number, record in enumerate(records, start=2):
        order_id = (record.get(order_id_column) or "").strip()
        customer_id = (record.get(customer_id_column) or "").strip()
        raw_amount = (record.get(amount_column) or "").strip()
        status = (record.get(status_column) or "").strip().upper()

        try:
            amount = float(raw_amount)
        except ValueError:
            _add_issue(
                issues,
                row_number,
                "Invalid amount",
                column_name=amount_column,
                details=f"The value '{raw_amount}' is not a valid number.",
                order_id=order_id,
            )
            continue

        if not customer_id:
            _add_issue(
                issues,
                row_number,
                "Missing customer ID",
                column_name=customer_id_column,
                details="Customer ID is empty.",
                order_id=order_id,
            )

        if order_id in seen_order_ids:
            _add_issue(
                issues,
                row_number,
                "Duplicate order ID",
                column_name=order_id_column,
                details=f"Order ID '{order_id}' appears more than once.",
                order_id=order_id,
            )
        else:
            seen_order_ids.add(order_id)

        if amount < 0:
            _add_issue(
                issues,
                row_number,
                "Negative order amount",
                column_name=amount_column,
                details=f"Order amount is negative: {amount}.",
                order_id=order_id,
            )

        if status not in VALID_STATUSES:
            _add_issue(
                issues,
                row_number,
                "Unrecognized order status",
                column_name=status_column,
                details=f"Status '{status}' is not an accepted order status.",
                order_id=order_id,
            )

    return issues


def _check_generic_dataset(headers, records):
    """Check any CSV dataset for missing values and duplicate records."""
    issues = []
    seen_records = {}

    for row_number, record in enumerate(records, start=2):
        for column_name in headers:
            value = record.get(column_name)
            if value is None or not str(value).strip():
                _add_issue(
                    issues,
                    row_number,
                    "Missing value",
                    column_name=column_name,
                    details=f"Column '{column_name}' is empty.",
                )

        record_signature = tuple(
            (record.get(column_name) or "").strip()
            for column_name in headers
        )

        if record_signature in seen_records:
            first_row = seen_records[record_signature]
            _add_issue(
                issues,
                row_number,
                "Duplicate row",
                details=f"This record duplicates CSV row {first_row}.",
            )
        else:
            seen_records[record_signature] = row_number

    return issues


def check_data_quality(file_path=None):
    """Scan a CSV file, using order checks or general dataset checks."""
    selected_file = Path(file_path) if file_path is not None else DATA_FILE
    headers, records = _read_csv(selected_file)

    normalized_headers = {header.casefold() for header in headers}

    if ORDER_COLUMNS.issubset(normalized_headers):
        issues = _check_order_dataset(headers, records)
    else:
        issues = _check_generic_dataset(headers, records)

    return {
        "total_records": len(records),
        "total_issues": len(issues),
        "issues": issues,
    }


if __name__ == "__main__":
    result = check_data_quality()

    print(f"Total records: {result['total_records']}")
    print(f"Total issues: {result['total_issues']}")
    print("\nDetected issues:")

    for issue in result["issues"]:
        print(
            f"Row {issue['row']}: {issue['issue']} "
            f"(Column: {issue.get('column_name') or 'N/A'}, "
            f"Order: {issue.get('order_id') or 'N/A'})"
        )
