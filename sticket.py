import argparse
from datetime import datetime, timedelta

def stamp_badge(in_time_str=None, md_file=r"C:\Users\m.borghi\Vault\Vault\Tecnocasa\timbrature.md"):
    if in_time_str is None:
        now = datetime.now()
        in_time = now.strftime("%H:%M")
    else:
        in_time = in_time_str
        now = datetime.strptime(in_time_str, "%H:%M")

    break_start = "13:00"
    break_end = "14:00"
    out_time = (now + timedelta(hours=9)).strftime("%H:%M")

    # Create or append to the markdown file
    with open(md_file, "a") as f:
        if f.tell() == 0:  # Write header if file is empty
            f.write("| in     | break start | break end | out     |\n")
            f.write("|--------|-------------|-----------|---------|\n")
        f.write(f"| {in_time} | {break_start}      | {break_end}     | {out_time} |\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Stamp your badge in markdown format.")
    parser.add_argument("in_time", nargs="?", default=None, help="Specify the 'in' time (format: HH:MM). If not provided, uses current time.")
    args = parser.parse_args()
    stamp_badge(args.in_time)
