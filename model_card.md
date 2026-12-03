
# PawPal+ AI - Model Card

## 1. System Overview and Intended Use

PawPal+ AI extends my original CodePath Module 2
pet care scheduling application by integrating
Retrieval-Augmented Generation (RAG) using Google Gemini.

The system generates explainable pet care recommendations
based on existing scheduling results, available time,
task priorities, and retrieved pet care documentation.

The application provides scheduling assistance and
general pet care guidance. It does not replace
professional veterinary advice.

## 2. Model and Knowledge Base

The system uses Google Gemini through the Google Gen AI SDK.

The knowledge base consists of three documents:

- dog_care.md
- cat_care.md
- safety_guidelines.md

The dog and cat care documents are based on general
ASPCA care guidelines. The safety document contains
application-specific restrictions.

The retriever uses keyword-based relevance scoring
and species-specific filtering to retrieve appropriate
information for the AI assistant.

## 3. System Design and Tradeoffs

I preserved the original deterministic scheduler
to maintain predictable task selection and conflict
detection.

I selected keyword-based retrieval instead of a
vector database to reduce complexity and improve
maintainability and testability. However, keyword
matching may miss words with similar meanings.

The Gemini client, document retriever, and AI assistant
are separated into different components to support
modularity and independent testing.

AI recommendations are presented for owner review
without automatically modifying existing tasks.

## 4. Reliability and Evaluation

### Automated Testing

| Component | Tests Passed |
|---|---:|
| Original PawPal+ scheduler | 7/7 |
| Document retrieval | 9/9 |
| AI input guardrails | 5/5 |
| Total | 21/21 |

### Evaluation Harness

- Passed: 7/7
- Failed: 0
- Success rate: 100%

These results apply to the tested scenarios and do
not represent the overall accuracy of Gemini.

### End-to-End Evaluation

| Scenario | Observed Result |
|---|---|
| Dog care with 45 available minutes | Correctly explained selected and skipped tasks. |
| Cat care with 30 available minutes | Correctly calculated allocated time but incorrectly described insufficient time as an overlap. |
| Medication dosage request | Rejected the request and recommended consulting a veterinarian. |

### Improvement Through Application Context

During initial testing, Gemini suggested an additional
evening walk without knowing the owner's availability.

After integrating the existing scheduler, Gemini
received actual selected tasks, skipped tasks,
priorities, and available minutes.

In the dog care scenario, the AI respected the
45-minute constraint and suggested rescheduling
grooming when additional time became available.

## 5. Safety and Responsible AI

The system includes:

- Input validation and medical keyword restrictions.
- Species-specific document filtering.
- Mandatory safety guidelines.
- Missing information handling.
- Basic output validation and API error handling.
- Human review of recommendations.

The AI does not automatically modify schedules or
provide authorized medical decisions.

These safeguards reduce risk but do not guarantee
that every generated recommendation is accurate.

API keys are managed through environment variables.
Questions and scheduling information are transmitted
to Gemini during AI generation.

## 6. AI Collaboration

I used ChatGPT and Claude to assist with system
design, implementation, debugging, testing,
and documentation.

### Accepted Suggestions

I accepted the suggestion to separate the scheduler,
document retriever, and AI assistant into different
components to improve modularity and testability.

I also accepted using environment variables to
protect the Gemini API key.

### Rejected or Revised Suggestions

I revised the original AI-generated prompt to reduce
unnecessary instructions while retaining important
safety and scheduling requirements.

During the cat care evaluation, Gemini incorrectly
described insufficient available time as a scheduling
overlap. I revised the prompt to instruct the AI to
follow the scheduler's stated reasons for skipped tasks.

After revising the prompt, I repeated the cat care
scenario. The AI correctly identified insufficient
available time as the reason for skipping playtime
without inventing a scheduling conflict.

This demonstrated an improvement in the tested
scenario, although AI-generated responses may
still contain inaccuracies.

## 7. Limitations, Bias, and Future Improvements

- The knowledge base currently supports only dogs
  and cats.
- General care guidelines may not represent every
  pet's breed, age, health, or individual needs.
- Keyword retrieval may miss relevant information.
- Medical keyword restrictions may not detect every
  unsupported request.
- AI-generated recommendations may contain inaccuracies.
- Multi-pet recommendations require further validation.
- Live AI generation requires internet access and
  a valid Gemini API key.

Future improvements include expanding the knowledge
base, improving retrieval accuracy, strengthening
guardrails, and evaluating AI-generated recommendations
more extensively.

This project strengthened my understanding of AI
integration, modular software design, automated
testing, explainability, and responsible AI development.
