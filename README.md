
## Overview
This project implements an end-to-end automated test suite for the SignSetu Video Caption Processing API.

The goal was to validate the complete lifecycle of a video caption processing pipeline while ensuring robustness, repeatability, and deep data integrity checks.

---

## Testing Strategy

The test suite is designed with the following principles:

- **End-to-End Validation**  
  Covers the full workflow from authentication to cleanup.

- **Resilience to Backend Instability**  
  The API exhibits inconsistent and asynchronous behavior, so tests are written to handle variability without becoming flaky.

- **Repeatability**  
  Each test run is independent and cleans up its own data to avoid interference between runs.

- **Bug Discovery-Oriented**  
  Tests are not limited to happy paths — they actively attempt to expose vulnerabilities and inconsistencies.

---

## Workflow Automated

The following lifecycle is fully automated:

1. Authenticate with the API (handled flexibly due to inconsistent behavior)
2. Create a new video record
3. Trigger caption generation
4. Poll the system to track processing status
5. Fetch generated captions
6. Delete the video to maintain a clean test environment

---

## Handling Asynchronous Processing

Caption generation is asynchronous and may not always complete reliably.

To handle this:
- Implemented a **polling mechanism with retries**
- Avoided fixed delays to reduce flakiness
- Allowed graceful continuation if processing does not complete (capturing it as a known issue)

---

## Data Integrity Validation

The test suite verifies:

- Caption data is retrievable after processing
- Response structures are handled dynamically (supports both object and list formats)
- Video deletion removes access to associated data

---

## Bugs & Vulnerabilities Identified

The following issues were consistently observed:

1. **Async Processing Instability**  
   Caption processing does not always reach a "processed" state.

2. **Duplicate Processing Allowed**  
   The API allows multiple processing triggers for the same video.

3. **Inconsistent Response Formats**  
   Captions endpoint returns both:
   - JSON object (`{ captions: [...] }`)
   - Raw list (`[...]`)

4. **Invalid ID Handling Inconsistency**  
   Different endpoints return different status codes (400 / 401 / 404).

5. **Authentication Inconsistency**  
   Some endpoints behave differently with or without authentication.

---

## Tech Stack

- Python
- Pytest
- Requests

---

## How to Run

Install dependencies:


pip install pytest requests


Run tests:


pytest -v


---

## Notes

- Tests are intentionally designed to be tolerant of backend inconsistencies while still highlighting them.
- The suite prioritizes stability and reproducibility over strict assertions where the backend behavior is unreliable.

---