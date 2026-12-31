import csv


def parse_amount(amount: str) -> int | None:
    amount = amount.strip()
    try:
        if amount.isdigit() is True:
            if 1 <= int(amount) <= 100000:
                return int(amount)
            else:
                return None
        else:
            return None
    except (ValueError, AttributeError):
        return None


def parse_kind(kind: str) -> str | None:
    formats: list[str] = [
        "paid",
        "refund"
    ]
    kind = kind.strip().lower()
    if kind in formats:
        return kind
    else:
        return None


assert parse_amount('0') is None
assert parse_kind('paid') == 'paid'
assert parse_kind('1') is None


def csv_death() -> None:
    with open(
        "payments.csv",
        "r",
        newline="",
        encoding="utf-8"
    ) as file:
        reader = csv.reader(file)
        next(reader)
        accepted: int = 0
        invalid: int = 0
        duplicate: int = 0
        duplicate_list: list[str] = []
        reports: dict[str, dict[str, int]] = {}
        for row in reader:
            operation_id = row[0].strip()
            branch = row[1].strip().upper()
            if not operation_id or not branch:
                invalid += 1
                continue
            kind = parse_kind(row[2])
            if kind is None:
                invalid += 1
                continue
            amount_rub = parse_amount(row[3])
            if amount_rub is None:
                invalid += 1
                continue
            if operation_id in duplicate_list:
                duplicate += 1
                continue
            if branch not in reports:
                reports[branch] = {
                    "paid_count": 0,
                    "refund_count": 0,
                    "net_rub": 0,
                }
            if kind == "refund":
                reports[branch]["refund_count"] += 1
                reports[branch]["net_rub"] -= amount_rub
            else:
                reports[branch]["paid_count"] += 1
                reports[branch]["net_rub"] += amount_rub
            duplicate_list.append(operation_id)
            accepted += 1
        print(f'accepted={accepted}')
        print(f'invalid={invalid}')
        print(f'duplicate={duplicate}')
    with open("report.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        headers: list[str] = [
            "branch",
            "paid_count",
            "refund_count",
            "net_rub"
        ]
        writer.writerow(headers)
        for branch, stats in sorted(reports.items()):
            paid_count = stats.get('paid_count')
            refund_count = stats.get('refund_count')
            net_rub = stats.get('net_rub')
            row = branch, paid_count, refund_count, net_rub
            writer.writerow(row)


if __name__ == "__main__":
    csv_death()
