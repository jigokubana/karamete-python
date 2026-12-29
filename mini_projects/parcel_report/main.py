import csv


def parse_weigh_p(weight_p: str) -> int | None:
    try:
        if weight_p.isdigit() is True:
            if 1 <= int(weight_p) <= 30000:
                return int(weight_p)
            else:
                return None
        else:
            return None
    except ValueError:
        return None


def parse_status(status: str) -> str | None:
    formats: list[str] = [
        "issued",
        "returned"
    ]
    if status in formats:
        return status
    else:
        return None


def report_writer() -> None:
    with open("parcels.csv", "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)
        already_exists: list[object] = []
        rows_count: int = 0
        duplicate_count: int = 0
        invalid_count: int = 0
        reports: dict[str, dict[str, int]] = {}
        for row in reader:
            parcel_id = row[0].strip()
            if parcel_id == "":
                invalid_count += 1
                continue
            point = row[1].strip().upper()
            if point == "":
                invalid_count += 1
                continue
            status = row[2].strip().lower()
            status = parse_status(status)
            if status is None:
                invalid_count += 1
                continue
            weight_p = row[3].strip()
            weight_p = parse_weigh_p(weight_p)
            if weight_p is None:
                invalid_count += 1
                continue
            if parcel_id in already_exists:
                duplicate_count += 1
                continue
            if point not in reports:
                reports[point] = {
                    "issued_count": 0,
                    "returned_count": 0,
                    "issued_weight_g": 0
                }
            if status == "issued":
                reports[point]["issued_count"] += 1
                reports[point]["issued_weight_g"] += weight_p
            else:
                reports[point]["returned_count"] += 1
            already_exists.append(parcel_id)
            rows_count += 1
        print(f'accepted={rows_count}')
        print(f'invalid={invalid_count}')
        print(f'duplicate={duplicate_count}')
    with open("report.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        headers = [
            "point",
            "issued_count",
            "returned_count",
            "issued_weight_g"
            ]
        writer.writerow(headers)
        for point, stats in sorted(reports.items()):
            writer.writerow([
                point,
                stats["issued_count"],
                stats["returned_count"],
                stats["issued_weight_g"]
            ])


if __name__ == "__main__":
    assert parse_weigh_p("00042") == 42
    assert parse_weigh_p("1_000") is None
    assert parse_status("invalid") is None
    report_writer()
