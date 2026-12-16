# Insurance Claim Completeness Checker

## Problem and Dataset Source
Claims staff need to find incomplete claims and request documents. The data is synthetic, made by generate_data.py. No real claimant data is used.

## AI Workflow and Prompts
CSV upload, validation, coded rule checks, redaction, then AI text for one selected claim, followed by code checks and human review. Prompts are in prompts/prompts.md.

## Model Used
openai/gpt-oss-20b via Groq API

## Test Results
To be filled in after running test-log.md.

## Improvement and Re-test
To be filled in after comparing prompt version 1 and version 2.

## Responsible AI Checks
- The app never approves or rejects a claim.
- Missing documents come only from coded rules.
- Personal details are redacted before API calls. Redaction can miss names.
- AI output is checked in code and must be reviewed by a person.

## Live App Link
[To be added after deployment.](https://insurance-claim-completeness-checker-ai-dy9wsf2b6axbqnsupibayg.streamlit.app/)
