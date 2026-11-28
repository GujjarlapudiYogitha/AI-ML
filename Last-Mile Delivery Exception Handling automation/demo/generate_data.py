"""Generate fresh, fictional inputs in a directory that stays out of Git."""

import argparse
import csv
import sqlite3
from pathlib import Path


DATA_DIR = Path(__file__).resolve().parents[1] / "Datasets Last-Mile Delivery"
LOG_FIELDS = (
    "shipment_id", "timestamp", "status_code", "status_description",
    "customer_id", "delivery_address", "package_type", "package_size",
    "attempt_number", "is_duplicate_scan",
)
TRUTH_FIELDS = (
    "shipment_id", "is_exception", "expected_resolution", "expected_tone",
    "should_escalate", "ground_truth_reasoning",
)
CUSTOMERS = [
    (1, "Avery Example", "VIP", "EMAIL", 5, 15),
    (2, "Taylor Example", "STANDARD", "SMS", 6, 0),
    (3, "Casey Example", "STANDARD", "SMS", 0, 0),
    (4, "Morgan Example", "VIP", "EMAIL", 1, 10),
    (5, "Riley Example", "STANDARD", "SMS", 0, 0),
    (6, "Jamie Example", "PREMIUM", "EMAIL", 3, 5),
    (7, "Dakota Example", "STANDARD", "SMS", 1, 0),
    (8, "Quinn Example", "VIP", "EMAIL", 4, 0),
    (11, "Jordan Example", "STANDARD", "SMS", 6, 0),
    (12, "Reese Example", "PREMIUM", "EMAIL", 1, 0),
]
# ZIP codes match the notebook's locker-tool test inputs.
LOCKERS = [
    (1, "10001", "AVAILABLE", "LARGE"),
    (2, "10002", "LIMITED", "MEDIUM"),
    (3, "10003", "FULL", "LARGE"),
    (4, "10004", "AVAILABLE", "SMALL"),
    (5, "10005", "LIMITED", "MEDIUM"),
    (6, "10006", "AVAILABLE", "LARGE"),
]
# Shipment, hour, status, note, customer, ZIP, type, size, attempt, duplicate
EVENTS = [
    (1, 8, "DELIVERED", "Recipient accepted the parcel.", 3, "10001", "STANDARD", "SMALL", 1, False),
    (2, 8, "ATTEMPTED", "No answer after ringing. Left a notice.", 1, "10003", "STANDARD", "MEDIUM", 1, False),
    (2, 9, "ATTEMPTED", "No answer after ringing. Left a notice.", 1, "10003", "STANDARD", "MEDIUM", 1, True),
    (3, 9, "ADDRESS_ISSUE", "Street found, but building number could not be located.", 5, "10002", "STANDARD", "SMALL", 1, False),
    (4, 9, "DAMAGED", "Fragile parcel box was crushed. Contents may be broken.", 8, "10004", "FRAGILE", "LARGE", 1, False),
    (5, 10, "ATTEMPTED", "Third visit failed. No answer and no buzzer at the entrance.", 2, "10003", "STANDARD", "MEDIUM", 3, False),
    (6, 10, "REFUSED", "Recipient declined delivery and said they did not order the parcel.", 7, "10001", "STANDARD", "SMALL", 1, False),
    (7, 11, "WEATHER_DELAY", "Snow closed the route. Estimated 5 hour delay.", 4, "10006", "PERISHABLE", "MEDIUM", 1, False),
    (7, 12, "WEATHER_DELAY", "Snow closed the route. Estimated 5 hour delay.", 4, "10006", "PERISHABLE", "MEDIUM", 1, True),
    (8, 11, "ATTEMPTED", "No one was available at the second delivery attempt.", 11, "10003", "STANDARD", "SMALL", 2, False),
    (9, 11, "DAMAGED", "Perishable parcel is leaking and may be spoiled.", 6, "10001", "PERISHABLE", "MEDIUM", 1, False),
    (2, 12, "ATTEMPTED", "Second visit. No answer. Left another notice.", 1, "10003", "STANDARD", "MEDIUM", 2, False),
    (10, 12, "SCANNED", "Routine depot sort scan.", 12, "10006", "STANDARD", "SMALL", 0, False),
]
EXPECTED = {
    2: ("RESCHEDULE", "FORMAL", "YES", "The locker is full; the VIP history requires review."),
    3: ("RESCHEDULE", "CASUAL", "NO", "Verify the address before redelivery."),
    4: ("REPLACE", "FORMAL", "YES", "Fragile damage merits replacement; VIP history requires review."),
    5: ("REROUTE_TO_LOCKER", "CASUAL", "YES", "Third attempt; pickup option is pending review."),
    6: ("RETURN_TO_SENDER", "CASUAL", "NO", "The customer explicitly refused delivery."),
    7: ("REPLACE", "FORMAL", "YES", "The weather delay exceeds the perishable threshold."),
    8: ("RESCHEDULE", "CASUAL", "YES", "The locker is full; repeated exceptions warrant review."),
    9: ("REPLACE", "FORMAL", "YES", "Compromised perishable must be removed and replaced."),
}


def write_csv(path, fields, rows):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(fields)
        writer.writerows(rows)


def generate_data(output_dir):
    # Refuse to overwrite existing inputs, including a local course dataset.
    output_dir.mkdir(parents=True, exist_ok=False)
    logs, truth = [], []
    for sid, hour, status, note, customer, zip_code, kind, size, attempt, duplicate in EVENTS:
        shipment = f"SHP-{sid:03d}"
        logs.append((
            shipment, f"2026-01-15T{hour:02d}:00:00", status, note,
            f"CUST-{customer:03d}", f"{sid} Example Lane, Demo City, {zip_code}",
            kind, size, attempt, duplicate,
        ))
        if duplicate or sid not in EXPECTED:
            reason = "Duplicate scan." if duplicate else "Routine event."
            truth.append((shipment, "NO", "N/A", "N/A", "N/A", reason))
        else:
            truth.append((shipment, "YES", *EXPECTED[sid]))
    write_csv(output_dir / "delivery_logs.csv", LOG_FIELDS, logs)
    write_csv(output_dir / "ground_truth.csv", TRUTH_FIELDS, truth)

    with sqlite3.connect(output_dir / "customers.db") as conn:
        conn.executescript("""
            CREATE TABLE customers (
                customer_id TEXT PRIMARY KEY, name TEXT, tier TEXT,
                preferred_channel TEXT, exceptions_last_90d INTEGER,
                active_credit REAL
            );
            CREATE TABLE lockers (
                locker_id TEXT PRIMARY KEY, address TEXT, zip_code TEXT,
                capacity_status TEXT, operating_hours TEXT, max_package_size TEXT
            );
        """)
        conn.executemany(
            "INSERT INTO customers VALUES (?, ?, ?, ?, ?, ?)",
            [(f"CUST-{i:03d}", *details) for i, *details in CUSTOMERS],
        )
        conn.executemany(
            "INSERT INTO lockers VALUES (?, ?, ?, ?, ?, ?)",
            [
                (f"LOC-{i:03d}", f"{i} Demo Plaza", zip_code, capacity, "8AM-8PM", size)
                for i, zip_code, capacity, size in LOCKERS
            ],
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=DATA_DIR)
    args = parser.parse_args()
    try:
        generate_data(args.output_dir)
    except FileExistsError:
        parser.error(f"{args.output_dir} already exists. Use a new output directory.")
    print(f"Generated synthetic inputs in {args.output_dir}")
