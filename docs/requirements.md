
# PawPal+ AI - System Requirements

## 1. Original Project

PawPal+ is a pet care scheduling application developed
during CodePath Module 2. It allows owners to manage
pets, schedule tasks, detect scheduling conflicts,
and track completed activities.

## 2. Project Objective

The objective is to extend PawPal+ into a trustworthy
AI-assisted pet care application that generates
personalized and explainable care recommendations
using existing scheduling logic and retrieved
pet care documentation.

## 3. Functional Requirements

| ID | Requirement |
|---|---|
| FR1 | The system shall allow owners to manage pets. |
| FR2 | The system shall schedule and prioritize tasks. |
| FR3 | The system shall detect scheduling conflicts. |
| FR4 | The system shall retrieve relevant pet care documents. |
| FR5 | The system shall generate AI-assisted care recommendations using retrieved information and existing schedules. |
| FR6 | The system shall explain its recommendations. |
| FR7 | The system shall handle missing or unsupported information safely. |
| FR8 | The system shall require owner approval before applying recommended schedule changes. |

## 4. Non-Functional Requirements

| ID | Requirement |
|---|---|
| NFR1 | Reliability: Existing scheduling tests must continue to pass. |
| NFR2 | Explainability: AI recommendations must include supporting reasons and sources. |
| NFR3 | Safety: The AI must not prescribe medication or provide veterinary diagnoses. |
| NFR4 | Maintainability: Components must have clearly defined responsibilities. |
| NFR5 | Reproducibility: Setup, execution, and testing instructions must be documented. |
| NFR6 | Privacy: Sensitive information and API keys must not be committed to GitHub. |

## 5. Reliability and Validation

The system will be evaluated using:

- Existing PawPal+ unit tests.
- Document retrieval tests.
- AI recommendation tests.
- Safety guardrail tests.
- End-to-end scenario tests.
- Human review of recommendations.

## 6. Baseline Testing Results

Before introducing AI functionality, the original
PawPal+ system passed all seven existing unit tests.

- Tests passed: 7
- Tests failed: 0
- Execution time: 0.05 seconds

## 7. Project Scope

The application provides pet care scheduling
assistance and general care recommendations.

It is not a replacement for professional
veterinary advice.
