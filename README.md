 QA Automation Test Suite – Video Processing API
OVERVIEW:
This project contains a comprehensive API test suitedesigned to validate and uncover critical issues in a video processing backend system.
The goal of this assignment was not just to test functionality, but to identify hidden vulnerabilities, logic flaws, and system inconsistencies.
-------------------------------------------------------------
 Tech Stack
Language: Python
Framework:Pytest
HTTP Client:Requests
Architecture: Modular (API Client + Test Layers)
-------------------------------------------------------------
 PROJECT STRUCTURE
QA-TEST-SUITE
│
├── tests
│   ├── test_flow.py          # End-to-end workflow tests
│   ├── test_negative.py      # Negative + edge case testing
│   └── conftest.py           # Shared fixtures (client setup)
│
├── utils/
│   └── api_client.py         # API abstraction layer
│
├── requirements.txt
└── README.md
-------------------------------------------------------------
 HOW TO RUN
bash
pip install -r requirements.txt
python -m pytest -v
-------------------------------------------------------------
TESTING STRATERGY
This suite focuses on:
 Functional Testing (happy paths)
 Negative Testing (invalid inputs, missing params)
 State Validation (processing lifecycle)
 Edge Case Handling
 Authorization & Security checks
 Concurrency / duplicate trigger scenario
-------------------------------------------------------------
  Bug Report (Critical Findings)
 BUG 1: Processing Never Completes
TEST: test_full, test_processing_status_consistency
ISSUE:
Video status never transitions to "completed".
Observed:
status = None / processing
Expected:
status = completed
Impact:
Breaks core workflowCaptions pipeline unusable
Severity: Critical
-------------------------------------------------------------
 BUG 2: Captions Accessible Before Processing
TEST:test_fetchbefore_processing
ISSUE:
Captions API returns 200 OK before processing starts.
Expected:
Should return error (e.g., 400 / 404)
Impact:
Violates processing lifecycle
Data integrity issue
Severity: Critical
-------------------------------------------------------------
BUG 3: Missing Video ID Still Returns Success
TEST:test_missing_video_id
ISSUE:
API accepts empty video ID and still returns 200 OK.
Expected:
Proper validation error
Impact:
 Input validation failure
 Potential security loophole
Severity: Critical
-------------------------------------------------------------
 BUG 4: List vs Single Video Endpoint Confusion
TEST: test_list_vs_single_video
ISSUE:
Request intended for a single video returns a list of all videos.
Expected:
GET /videos/{id} → single object
Actual:
GET /videos → returns list
Impact:
API design inconsistency
Breaks client-side logic
Severity: Critical
-------------------------------------------------------------
 BUG 5: Processing Status API Returns Invalid Data
TEST:test_processing_status_consistency
ISSUE:
Status field returns None instead of valid states.
Observed:
[None, None, None, None, None]
Expected:
pending → processing → completed
Impact:
Cannot track processing state
System unreliable
Severity: CriticaL Test Results Summary
-------------------------------------------------------------
Total Tests: 16
Passed: 11
Failed: 5 (Critical Bugs Identified)
-------------------------------------------------------------
 Key Observations
* Backend lacks input validation
* Processing workflow is unstable
* API design is inconsistent
* State transitions are not reliable
* Error handling is weak or missing
-------------------------------------------------------------
Conclusion
This test suite goes beyond basic validation and successfully uncovers critical backend flaws in:
* Business logic
* API design
* State management
* Input validation
-------------------------------------------------------------
The findings highlight significant areas for improvement in system reliability and robustness.
Author: Simran Lakhotia
Role:QA Intern Candidate
