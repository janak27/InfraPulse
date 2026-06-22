import socket

from concurrent.futures import ThreadPoolExecutor


COMMON_PORTS = [
    22,    # SSH
    80,    # HTTP
    443,   # HTTPS
    3306,  # MySQL
    5432,  # PostgreSQL
    6379   # Redis
]


def scan_port(host, port):

    try:

        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(1)

        result = sock.connect_ex((host, port))

        sock.close()

        if result == 0:

            return port

    except Exception:

        return None


def scan(host):

    open_ports = []

    with ThreadPoolExecutor(
        max_workers=20
    ) as executor:

        results = executor.map(
            lambda port: scan_port(host, port),
            COMMON_PORTS
        )

        for port in results:

            if port:

                open_ports.append(port)

    return open_ports