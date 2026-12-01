# SQA Project Report

**Team Name:** SOLO

## 1. Completed Tasks

I created a public GitHub repository, updated the README, implemented fuzz testing for 10 Python methods, and added forensic logging to 10 Python methods. 

Fuzz testing completed 1,000 tests and found 27 unexpected exceptions in the getSingleDict4MultiDocs method. These exceptions were documented as one potential bug. The GitHub Actions workflow ran successfully.

## 2. How to Identify My Implementation

fuzz.py – Fuzz testing implementation.
parser.py – Forensic logging for 10 methods.
.github/workflows/python.build.yml – Continuous integration.
FUZZ_REPORT.md – Fuzz testing results and potential bug.
Forensics_Log.txt – Forensic execution logs.
CI_Success.png – Continuous integration evidence.
Fuzz_Test_Results.png – Fuzz testing evidence.
Forensics_Results.png – Forensics evidence.

## 3. How to Replicate My Work

1. Clone or download the repository.
2. Install Python 3.11 and the dependencies listed in the workflow file.
3. Run `python TEST_PARSING.py`.
4. Run `python fuzz.py` to generate fuzz testing results and forensic logs.
5. Open the GitHub Actions tab to view the automated testing results.

## 4. What I Learned

I learned how fuzz testing can find unexpected errors in Python code. I learned how forensic logging helps identify errors and track function execution. I also learned how GitHub Actions can automatically run tests when changes are made to a repository.

# AI Disclosure Statement
The author(s) would like to acknowledge the use of ChatGPT a language model developed by OpenAI, in the preparation of this assignment. ChatGPT was used in the following way(s) in this assignment: installation, troubleshooting, helper functions, and resolving unanticipated issues and errors throughout this project.
