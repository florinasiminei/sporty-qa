# Sporty QA Take-Home Task

This is my take-home submission for the Single Bet Placement feature. I kept the automation small on purpose because the brief asks for two high-value tests and puts more weight on test selection, structure, and reasoning than on a large suite.

## Stack

- Python 3
- Pytest
- Selenium WebDriver with desktop Chrome
- Python `requests` for API checks

Target application:

```text
https://qae-assignment-tau.vercel.app/?user-id=<your-user-id>
```

## Prerequisites

- Python 3 installed and available from PowerShell.
- Google Chrome installed locally for the UI test.
- Network access to `https://qae-assignment-tau.vercel.app`.
- A valid candidate `USER_ID`.

## Project Structure

```text
assignment/   Original assignment PDFs
docs/         Manual test plan, execution notes, bug reports, strategy note
tests/        One UI test and one API test
pages/        Small Selenium page objects
clients/      API helper used by the tests
```

## Setup

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Set the candidate user id locally before running tests:

```powershell
$env:USER_ID="<your-user-id>"
```

Optional: run the UI test with a visible Chrome window:

```powershell
$env:HEADLESS="false"
```

## Run Tests

```powershell
pytest
pytest tests\ui
pytest tests\api
```

The suite contains:

- one UI journey test for placing a valid single bet;
- one API validation test for rejecting a negative stake.

Manual execution notes and bug reports are in `docs/execution_results_and_bugs.md`.
