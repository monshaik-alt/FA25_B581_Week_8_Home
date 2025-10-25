 # Week 8 – FHIR REST API & Validation Assignment

##  Overview
This assignment focused on interacting with a public FHIR R4 server using Postman and Python.  
We practiced RESTful operations (GET, POST, SEARCH), validation of resources against custom profiles, and linking related resources.

FHIR Base URL:  
`http://159.203.105.138:8080/fhir/`

## Exercise 1 Basic FHIR Operations

### 1A GET Condition by ID
- Searched for a Condition resource using resource ID
- Verified successful response in JSON format and status 200 OK
- Learned that correct endpoint format is:  
  `GET /Condition/<id>`

### 1B POST Practitioner
- Created a Practitioner JSON file with required fields (name, active, gender)
- Tested using Postman returned 201 Created
- Confirmed new Practitioner ID was generated

### 1C Search Practitioner by `_lastUpdated`
- Created a Practitioner JSON with required elements
- Used correct headers for POST
- Response returned: 201 Created
- Confirmed Practitioner successfully stored on server


## Exercise 2 Validation & Linking

### 2A Create & Validate Patient
- Created a new Patient with required elements
- Added correct profile reference: `my-patient-profile`
- Validation success message shown in Postman 

### 2B Create Condition for the Patient
- Added SNOMED CT code for Condition code
- Linked to previously created Patient 
- Validation passed against my-condition-profile 

### 2C  Search Condition With Linked Patient
- Searched for Condition by SNOMED CT code
- Confirmed the linked Patient was correctly referenced


## Issues & Troubleshooting
- Faced validation failures initially due to missing required fields, but fixed them by adding necessary elements like gender and identifiers.
- Some POST requests failed until correct headers (`Content-Type: application/fhir+json`) were added.
- Linking did not work at first because Patient reference was missing in Condition, and updating that fixed the issue.
- It took a lot of time to complete the assignment because each step had to be tested and corrected multiple times in Postman and taking postman took alot of time in post request.


## What I Learned
- How to use Postman with FHIR APIs
- Validating resources using profiles
- Linking Condition  Patient using references
- Importance of correct headers and required elements
- How to write README file

##  Conclusion
This assignment took a really lot of time and efforts because I had to carefully test each step and understand how FHIR validation works. But finally, I completed all the required tasks and learned a lot from it.


