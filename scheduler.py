import argparse
import schedule
import time

from diagnostics.diagnose import run_diagnostics


parser = argparse.ArgumentParser(
    description="InfraPulse Scheduler"
)

parser.add_argument("host")

parser.add_argument(
    "--interval",
    type=int,
    default=10,
    help="Interval in seconds"
)

args = parser.parse_args()


def monitor():

    print("\nRunning diagnostics...\n")

    result = run_diagnostics(
        args.host
    )

    print(result)


schedule.every(
    args.interval
).seconds.do(
    monitor
)

print(
    f"Monitoring {args.host} every {args.interval} seconds..."
)

monitor()

while True:

    schedule.run_pending()

    time.sleep(1)