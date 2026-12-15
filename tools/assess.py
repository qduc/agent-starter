"""Summarize one independent baseline and candidate run per ticket."""

import argparse
import csv
from collections import Counter

ARMS = ("baseline", "candidate")
FIELDS = ("requested_met", "regression", "constraints_met", "assisted")
HEADER = ["ticket", "arm", *FIELDS, "review_minutes"]
SUCCESS = ("yes", "no", "yes", "no")


def read_trials(source):
    rows = csv.reader(source, strict=True)
    if next(rows, None) != HEADER:
        raise ValueError("expected header " + ",".join(HEADER))
    trials = {}
    for row in rows:
        location = f"line {rows.line_num}"
        if len(row) != len(HEADER):
            raise ValueError(f"{location}: expected {len(HEADER)} columns")
        ticket, arm, *facts, minutes = row
        if not ticket or ticket != ticket.strip() or arm not in ARMS:
            raise ValueError(f"{location}: invalid ticket or arm")
        pair = trials.setdefault(ticket, {})
        if arm in pair:
            raise ValueError(f"{location}: duplicate {arm} for {ticket}")
        for field, fact in zip(FIELDS, facts):
            if fact not in ("yes", "no", "?"):
                raise ValueError(f"{location}: expected yes, no or ? for {field}")
        if minutes != "?" and not (minutes.isascii() and minutes.isdecimal()):
            raise ValueError(f"{location}: expected whole review_minutes or ?")
        pair[arm] = (tuple(facts), None if minutes == "?" else int(minutes))
    if not trials:
        raise ValueError("no tickets")
    for ticket, pair in trials.items():
        for arm in ARMS:
            if arm not in pair:
                raise ValueError(f"{ticket}: missing {arm}")
    return trials


def report(trials):
    print(f"Paired tickets: {len(trials)}")
    for arm in ARMS:
        facts, minutes = zip(*(pair[arm] for pair in trials.values()))
        print(arm)
        for field, values in zip(FIELDS, zip(*facts)):
            print(f"  {field}: {values.count('yes')} yes, {values.count('no')} no, "
                  f"{values.count('?')} unknown")
        print(f"  unassisted full successes: {facts.count(SUCCESS)}")
        total = sum(value for value in minutes if value is not None)
        print(f"  review_minutes: {total} recorded, {minutes.count(None)} unknown")

    outcomes = Counter()
    for pair in trials.values():
        baseline, candidate = (pair[arm][0] for arm in ARMS)
        if "?" in baseline + candidate:
            outcomes["incomplete"] += 1
        elif candidate == SUCCESS and baseline != SUCCESS:
            outcomes["wins"] += 1
        elif baseline == SUCCESS and candidate != SUCCESS:
            outcomes["losses"] += 1
        else:
            outcomes["ties"] += 1
    print("Candidate vs baseline on unassisted full success")
    labels = ("wins", "losses", "ties", "incomplete")
    print("  " + ", ".join(f"{key}={outcomes[key]}" for key in labels))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8", newline="") as source:
            report(read_trials(source))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
