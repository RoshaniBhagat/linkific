import requests

BASE_URL = "https://reqres.in/api/users"


def get_all_pages():

    page = 1

    all_users = []

    while True:

        response = requests.get(BASE_URL, params={"page": page})

        if response.status_code != 200:
            break

        data = response.json()

        all_users.extend(data["data"])

        if page >= data["total_pages"]:
            break

        page += 1

    return all_users


if __name__ == "__main__":

    users = get_all_pages()

    print("Total Users:", len(users))