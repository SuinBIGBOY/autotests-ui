# UI Course Automation Tests

This project implements automated tests for
the [UI Course Test Application](https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/login). The
tests are written using **Python**, **Pytest**, **Allure** and **Playwright**. The test application’s source code is available
on [GitHub](https://github.com/Nikita-Filonov/qa-automation-engineer-ui-course).

## Project Overview

The goal of this project is to automate the testing of the UI Course application. The automated tests verify various
functionalities of the application to ensure its stability and correctness. The project structure follows best practices
for organizing test code with clear, maintainable scripts.

## Getting Started

### Clone the Repository

To get started, clone the project repository using Git:

```bash
git clone https://github.com/SuinBIGBOY/autotests-ui.git
cd autotests-ui
```
### Create a Virtual Environment

It's recommended to use a virtual environment to manage project dependencies. Follow the instructions for your operating
system:

#### Linux / MacOS

```bash
python3 -m venv venv
source venv/bin/activate
```

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Install Dependencies

Once the virtual environment is activated, install the project dependencies listed in `requirements.txt`:

```bash
pip install -r requirements.txt
```
### Configure Environment Variables

Before running the tests, create a `.env` file from the provided `.env.example` template:

#### Linux / MacOS

```bash
cp .env.example .env
```

#### Windows

```bash
copy .env.example .env
```
Open `.env` and fill in the required parameters (`TEST_USER.EMAIL`, `TEST_USER.USERNAME`, `TEST_USER.PASSWORD`). Default values for `APP_URL`, `HEADLESS`, `BROWSERS`, and `TEST_DATA.IMAGE_PNG_FILE` are already pre-configured.

### Additional Playwright Setup (if needed)

If you're running Playwright for the first time, you might need to install the required browsers:

```bash
playwright install
```

### Running the Tests with Allure Report Generation

To run the tests and generate an Allure report, use the following command:

```bash
pytest -m "regression" --alluredir=./allure-results
```
This will execute all tests in the project and display the results in the terminal.

### Viewing the Allure Report

After the tests have been executed, you can generate and view the Allure report with:

```bash
allure serve allure-results
```

This command will open the Allure report in your default web browser.

## CI/CD Configuration
Sensitive test credentials (`TEST_USER.EMAIL`, `TEST_USER.USERNAME`, `TEST_USER.PASSWORD`) are excluded from version control via `.gitignore`. In CI/CD pipelines (GitHub Actions), these variables are stored securely in **Repository Secrets / Variables** and injected automatically during test execution.