
# CarWise AI – Project Test Log

## Project Name
Used Car Price Insight Assistant

## Testing Environment
- Language: Python
- Framework: Streamlit
- Data Processing: Pandas
- AI Provider: Groq API
- AI Model: openai/gpt-oss-120b

## Test Cases

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC01 | Upload valid used_cars.csv | Dataset loads successfully | Dataset loaded | PASS |
| TC02 | Upload empty CSV | Empty file error displayed | Empty file detected | PASS |
| TC03 | Upload CSV with missing columns | Missing columns reported | Missing columns detected | PASS |
| TC04 | Upload CSV with text in year column | Invalid numeric value reported | Invalid year detected | PASS |
| TC05 | Upload CSV with negative kilometres | Negative value rejected | Negative kilometres detected | PASS |
| TC06 | Select a valid car | Car details displayed | To be tested | PENDING |
| TC07 | Find comparable cars | Matching cars displayed | To be tested | PENDING |
| TC08 | Generate price explanation | AI explanation generated | To be tested | PENDING |
| TC09 | Generate purchase checklist | Checklist generated | To be tested | PENDING |
| TC10 | Generate negotiation points | Exactly 3 points generated | To be tested | PENDING |
| TC11 | Select a car with fewer than 3 comparables | Not enough data message displayed | To be tested | PENDING |
| TC12 | Test a car with 0 kilometres | App handles the value correctly | To be tested | PENDING |

## Prompt Improvement and Retesting

- Initial prompt: To be documented.
- Prompt modification: To be documented.
- Retest result: To be documented.

## Testing Summary

CSV validation tests completed successfully.
Remaining functional and AI tests are pending.
