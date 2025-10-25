import requests

BASE_URL = "http://159.203.105.138:8080/fhir/"


def get_condition_by_id(base_url: str, condition_id: str):
    url = f"{base_url}Condition/{condition_id}"
    resp = requests.get(url, headers={"Accept": "application/fhir+json"})
    return resp


if __name__ == "__main__":
    print(get_condition_by_id(BASE_URL, "11"))


def post_practitioner(base_url: str, practitioner_json: dict):
    url = f"{base_url}Practitioner"
    resp = requests.post(url, headers={"Accept": "application/fhir+json",
                                       "Content-Type": "application/fhir+json"},
                         json=practitioner_json)
    return resp


if __name__ == "__main__":
    print(post_practitioner(BASE_URL, {
        "resourceType": "Practitioner",
        "name": [
            {"use": "official", "family": "Bella", "given": ["Annie"]}
        ],
        "gender": "female",
        "active": True
    }))


def search_practitioners_updated_after(base_url: str, date: str):
    url = f"{base_url}Practitioner"
    resp = requests.get(url, headers={"Accept": "application/fhir+json"},
                        params={"_lastUpdated": f"gt{date}"})
    return resp


if __name__ == "__main__":
    print(search_practitioners_updated_after(BASE_URL, "2025-10-20"))


def search_female_patients_by_birthdate(base_url: str, date: str):
    url = f"{base_url}Patient"
    resp = requests.get(
        url,
        headers={"Accept": "application/fhir+json"},
        params={"gender": "female", "birthdate": f"gt{date}"}
    )
    return resp


if __name__ == "__main__":
    print(search_female_patients_by_birthdate(BASE_URL, "2000-01-01"))


def search_practitioners_sorted(base_url: str, sort_field: str):
    url = f"{base_url}Practitioner"
    resp = requests.get(url,
                        headers={"Accept": "application/fhir+json"},
                        params={"_sort": sort_field})
    return resp


if __name__ == "__main__":
    print(search_practitioners_sorted(BASE_URL, "_lastUpdated"))


def search_male_patients_count_5(base_url: str):
    url = f"{base_url}Patient"
    resp = requests.get(url, headers={"Accept": "application/fhir+json"},
                        params={"gender": "male", "_count": 5})
    return resp


if __name__ == "__main__":
    print(search_male_patients_count_5(BASE_URL))
