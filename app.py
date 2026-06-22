import argparse

from diagnostics.ping import ping_host
from diagnostics.dns_lookup import lookup
from diagnostics.health_check import check
from diagnostics.port_scanner import scan
from diagnostics.diagnose import run_diagnostics

from utils.formatter import display_diagnostics
from utils.report_generator import generate_report


parser = argparse.ArgumentParser(
    description="Network Diagnostic Tool"
)

subparsers = parser.add_subparsers(dest="command")

# -------------------
# Ping
# -------------------
ping_parser = subparsers.add_parser("ping")
ping_parser.add_argument("host")

# -------------------
# DNS
# -------------------
dns_parser = subparsers.add_parser("dns")
dns_parser.add_argument("host")

# -------------------
# Health Check
# -------------------
health_parser = subparsers.add_parser("health")
health_parser.add_argument("url")

# -------------------
# Port Scanner
# -------------------
scan_parser = subparsers.add_parser("scan")
scan_parser.add_argument("host")

# -------------------
# Diagnose
# -------------------
diagnose_parser = subparsers.add_parser("diagnose")

diagnose_parser.add_argument("host")

diagnose_parser.add_argument(
    "--save",
    action="store_true",
    help="Save report as JSON"
)

args = parser.parse_args()


def diagnose_command():

    result = run_diagnostics(args.host)

    display_diagnostics(result)

    if args.save:

        filename = generate_report(result)

        print(f"\nReport saved: {filename}")


commands = {

    "ping": lambda: print(
        ping_host(args.host)
    ),

    "dns": lambda: print(
        lookup(args.host)
    ),

    "health": lambda: print(
        check(args.url)
    ),

    "scan": lambda: print(
        scan(args.host)
    ),

    "diagnose": diagnose_command,
}


if args.command:

    commands[args.command]()

else:

    parser.print_help()