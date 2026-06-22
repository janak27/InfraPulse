from diagnostics.ping import ping_host
from diagnostics.dns_lookup import lookup
from diagnostics.port_scanner import scan
from diagnostics.health_check import check

from utils.logger import log_info, log_error


def run_diagnostics(host):

    log_info(f"Starting diagnostics for {host}")

    result = {
        "host": host
    }

    # DNS

    try:

        result["dns"] = lookup(host)

    except Exception as e:

        result["dns"] = str(e)

        log_error(f"DNS failed: {e}")

    # Ping

    try:

        ping_output = ping_host(host)

        if "packet loss" in ping_output:

            result["ping"] = "Reachable"

        else:

            result["ping"] = "Unknown"

    except Exception as e:

        result["ping"] = "Failed"

        log_error(f"Ping failed: {e}")

    # Health Check

    try:

        result["health"] = check(
            f"https://{host}"
        )

    except Exception as e:

        result["health"] = {

            "status": "N/A",

            "response_time_ms": 0,

            "error": str(e)

        }

        log_error(f"Health check failed: {e}")

    # Port Scan

    try:

        result["open_ports"] = scan(host)

    except Exception as e:

        result["open_ports"] = []

        log_error(f"Port scan failed: {e}")

    log_info(f"Diagnostics completed for {host}")

    return result