import socket


def lookup(host):

    try:
        ip = socket.gethostbyname(host)

        return f"{host} -> {ip}"

    except Exception as e:

        return str(e)