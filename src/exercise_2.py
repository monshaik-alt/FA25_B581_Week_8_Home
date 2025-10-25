import requests
import json

BASE_URL = "http://159.203.105.138:8080/fhir/"
headers = {"Accept": "application/fhir+json", "Content-Type": "application/fhir+json"}

patient = {
    "resourceType": "Patient",
    "active": True,
    "identifier": [{"system": "http://example.org/mrn", "value": "P494A"}],
    "name": [{"use": "official", "family": "Bhatt", "given": ["Alia"]}],
    "gender": "female",
    "birthDate": "1999-03-03",
    "deceasedBoolean": False,
    "address": [{
        "text": "45 Meadow Lane, Springfield, IL 62704",
        "line": ["45 Meadow Lane"],
        "city": "Springfield",
        "district": "Sangamon",
        "state": "IL",
        "postalCode": "62704",
        "country": "US"
    }]
}




condition = {
    "resourceType": "Condition",
    "clinicalStatus": {"coding": [{"system": "http://terminology.hl7.org/CodeSystem/condition-clinical", "code": "active"}]},
    "verificationStatus": {"coding": [{"system": "http://terminology.hl7.org/CodeSystem/condition-ver-status", "code": "confirmed"}]},
    "category": [{"coding": [{"system": "http://terminology.hl7.org/CodeSystem/condition-category", "code": "encounter-diagnosis"}]}],
    "code": {"coding": [{"system": "http://snomed.info/sct", "code": "44054006", "display": "Diabetes mellitus type 2"}]},
    "severity": {"coding": [{"system": "http://snomed.info/sct", "code": "255604002", "display": "Mild"}]},
    "bodySite": [{"coding": [{"system": "http://snomed.info/sct", "code": "113331007", "display": "Endocrine system structure"}]}],
    "subject": {"reference": "Patient/497"},
    "onsetDateTime": "2025-10-25"
}

create = requests.post(f"{BASE_URL}Condition", headers=headers, data=json.dumps(condition))
validate = requests.post(f"{BASE_URL}Condition/$validate?profile=http://example.org/StructureDefinition/my-condition-profile",
                         headers=headers, data=json.dumps(condition))

print(create.status_code, "Condition created")
print(validate.status_code, "Condition validated")


url = f"{BASE_URL}Condition?code=http://snomed.info/sct|44054006&_include=Condition:subject&_count=50"
resp = requests.get(url, headers=headers)

print(resp.status_code)
print(resp.text)