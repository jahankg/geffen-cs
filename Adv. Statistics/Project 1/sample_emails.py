#!/usr/bin/env python3
"""
Sample student emails from a CSV and print a Gmail-ready list.

Expected CSV columns: name, email, graduation_year
"""
import sys
import pandas as pd
from pathlib import Path

def main():
    csv = "database.csv"
    n = 100
    unique = True
    domain_filter = "geffenacademy.ucla.edu"
    out_file = "sample_emails.txt"

    try:
        df = pd.read_csv(csv)
    except Exception as e:
        print(f"Error reading {csv}: {e}", file=sys.stderr)
        sys.exit(1)

    if "email" not in df.columns:
        print("CSV must contain an 'email' column.", file=sys.stderr)
        sys.exit(1)

    # Keep only valid-looking emails
    emails = df["email"].astype(str).str.strip()
    emails = emails[emails.str.contains(r".+@.+\..+", na=False)]

    # Domain filter
    dom = domain_filter.lower().lstrip("@")
    emails = emails[emails.str.lower().str.endswith("@" + dom)]

    if unique:
        emails = emails.drop_duplicates()

    # If requested n is larger than available, cap it
    n = min(n, len(emails))
    if n == 0:
        print("No emails available after filtering.", file=sys.stderr)
        sys.exit(2)

    sample = emails.sample(n=n, random_state=None, replace=False).tolist()

    # Gmail-ready: comma + space separated (works in To/CC/BCC)
    out_str = ", ".join(sample)

    # Print to stdout for copy-paste
    print(out_str)

    # Save to file
    out_path = Path(out_file)
    try:
        out_path.write_text(out_str, encoding="utf-8")
    except Exception as e:
        print(f"Warning: couldn't write to {out_path}: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()
