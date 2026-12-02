
# Module 4 - Applied AI System (Week 8)

## AI Tools Used

- ChatGPT
- Claude

## 1. Architecture and Design

I used ChatGPT to help design an architecture that
integrates RAG into my original PawPal+ application.

I accepted the suggestion to preserve the existing
scheduler and separate document retrieval, AI generation,
and the Gemini client into different components.

This improved modularity and maintainability.

## 2. Implementation

AI assisted me with implementing:

- Document retrieval and relevance scoring.
- Species-specific document filtering.
- Input validation and safety guardrails.
- Prompt construction.
- Gemini API integration.
- Streamlit integration.

I reviewed the generated code and made adjustments
to maintain consistency with my original project.

I also used Claude to correct indentation and
minor Python implementation issues.

## 3. Debugging

During Gemini integration, I encountered an invalid
API key error.

AI helped me identify the error through exception
handling and configure a valid API key using
environment variables.

I also resolved a GitHub authentication issue when
transferring development from my desktop to my laptop.

## 4. Accepted and Revised AI Suggestions

### Accepted

- Preserve the original deterministic scheduler.
- Use keyword-based document retrieval.
- Separate the Gemini client from the AI assistant.
- Use environment variables for API credentials.
- Present recommendations for owner review.

### Revised

- Simplified the original AI-generated prompt to
  avoid unnecessary instructions.
- Revised the prompt after Gemini incorrectly
  described insufficient available time as a
  scheduling overlap.
- Limited additional unit tests to avoid unnecessary
  complexity while maintaining reliability evidence.

## 5. Testing and Verification

I verified the application using automated tests,
an evaluation script, and Streamlit demonstrations.

Results:

- Unit tests: 21/21 passed.
- Guardrail evaluation: 7/7 passed.
- Three end-to-end scenarios performed.

The tests demonstrated the expected behavior of
the scheduler, document retrieval, and input
guardrails. They do not guarantee the accuracy
of every AI-generated recommendation.

## 6. Reflection

AI helped me develop, debug, and evaluate the
application. However, I learned that AI-generated
suggestions must be reviewed and tested rather
than automatically accepted.

Preserving deterministic scheduling logic and
using AI for explainable recommendations helped
maintain predictable application behavior.
