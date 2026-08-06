import time
import requests


def make_request(url, retries=3, delay=3):

    for attempt in range(retries):

        try:

            response = requests.get(url, timeout=15)

            response.raise_for_status()

            return response

        except Exception as e:

            print(f"Attempt {attempt+1} failed : {e}")

            if attempt < retries-1:

                time.sleep(delay)

    return None