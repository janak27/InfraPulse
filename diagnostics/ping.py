import subprocess
import platform


def ping_host(host):

    command = ["ping"]

    if platform.system() == "Windows":
        command += ["-n", "4"]
    else:
        command += ["-c", "4"]

    command.append(host)

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True
        )

        return result.stdout

    except Exception as e:
        return str(e)