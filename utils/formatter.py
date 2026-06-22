def display_diagnostics(result):

    print("\n=========================")
    print(" Network Diagnostics")
    print("=========================")

    print(f"\nHost: {result['host']}")

    print(f"\nDNS: {result['dns']}")

    print(f"\nPing: {result['ping']}")

    health = result["health"]

    print(
        f"\nHealth: "
        f"{health['status']} "
        f"({health['response_time_ms']} ms)"
    )

    print(f"\nOpen Ports: {result['open_ports']}")

    print()