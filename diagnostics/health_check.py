import time

import requests


def check(url):

    try:

        start = time.perf_counter()

        response = requests.get(
            url,
            timeout=5
        )

        end = time.perf_counter()

        return {

            "url": url,

            "status": response.status_code,

            "response_time_ms": round(
                (end - start) * 1000,
                2
            ),

            "healthy": response.ok
        }

    except requests.exceptions.Timeout:

        return {

            "url": url,

            "status": "TIMEOUT",

            "healthy": False
        }

    except requests.exceptions.ConnectionError:

        return {

            "url": url,

            "status": "CONNECTION_ERROR",

            "healthy": False
        }

    except Exception as e:

        return {

            "url": url,

            "status": "ERROR",

            "healthy": False,

            "error": str(e)
        }