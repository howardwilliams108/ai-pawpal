
# PawPal+ AI

## Project Overview

PawPal+ AI is an AI-assisted pet care scheduling
application that extends my original PawPal+ project
from CodePath Module 2.

The original application allowed pet owners to manage
their pets, schedule care tasks, detect scheduling
conflicts, and track completed activities.

The extended application integrates Retrieval-Augmented
Generation (RAG) using Google Gemini to provide
explainable pet care recommendations based on existing
scheduling results and retrieved care documentation.

## Features

### Original Features

- Pet and owner management
- Task scheduling and prioritization
- Daily and weekly recurring tasks
- Scheduling conflict detection
- Task completion tracking
- Daily planning based on available time

### New AI Features

- Custom pet care knowledge base
- Keyword-based document retrieval
- Document relevance scoring
- Species-specific document filtering
- Gemini-powered recommendations
- Input validation and safety guardrails
- Basic output validation and error handling
- Retrieved source identification
- Human review of AI recommendations

## System Architecture

The application combines the original deterministic
scheduler with a RAG-based AI planning assistant.

The scheduler determines which tasks fit within the
owner's available time. The AI assistant uses these
results and retrieved documents to generate explainable
recommendations.

The AI does not automatically modify existing tasks.

Architecture diagram:
[System Architecture](diagrams/architecture.mmd)

Original class diagram:
[UML Class Diagram](diagrams/uml.mmd)

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- Google Gen AI SDK
- Pytest
- Mermaid
- Git and GitHub

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/howardwilliams108/ai-pawpal.git
cd ai-pawpal
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

A Gemini API key is required for live AI recommendations.

Configure the API key in PowerShell:

```powershell
$key = Read-Host "Enter Gemini API key" -AsSecureString
$env:GEMINI_API_KEY = [System.Net.NetworkCredential]::new("", $key).Password.Trim()
```

API keys should never be committed to GitHub.

## Running the Application

```bash
python -m streamlit run app.py
```

1. Add a pet.
2. Create pet care tasks.
3. Enter a planning date and available time.
4. Enter a question for the AI Planning Assistant.
5. Generate an AI care plan.
6. Review the selected tasks, skipped tasks,
   recommendations, and retrieved sources.

## Running Tests

```bash
python -m pytest -v
```

Verified testing result:

```text
21 passed in 0.05s
```

| Test Component | Passed |
|---|---:|
| Original PawPal+ scheduler | 7/7 |
| Document retrieval | 9/9 |
| AI input guardrails | 5/5 |
| Total | 21/21 |

## Evaluation Harness

Run the evaluation script:

```bash
python evaluate.py
```

Verified evaluation output:

```text
===== Evaluation Summary =====
Passed: 7/7
Failed: 0
Success rate: 100.00%
```

The evaluation script tests predefined input
validation and safety guardrail scenarios.

These results do not represent the overall accuracy
of the Gemini language model.

## Example Interactions

### Example 1: Dog Care Scheduling

Input:
- Species: Dog
- Available time: 45 minutes
- Morning walk: 30 minutes
- Breakfast: 15 minutes
- Grooming: 20 minutes

Question:

```text
How can I improve Buddy's care schedule given
my available time?
```

Observed result (summarized):

```text
Selected:
Morning walk
Breakfast

Skipped:
Grooming - Not enough available time

AI recommendation:
Maintain the existing routine and consider
rescheduling grooming when more time is available.

Retrieved sources:
dog_care.md
safety_guidelines.md
```

### Example 2: Cat Care Scheduling

Input:
- Species: Cat
- Available time: 30 minutes
- Breakfast: 15 minutes
- Litter box cleaning: 10 minutes
- Playtime: 20 minutes


Question:

```text
How should I organize my cat's feeding, litter box
cleaning, and playtime with my available time?
```


Observed result (summarized):

```text
Selected:
Breakfast
Litter box cleaning

Skipped:
Playtime

Total allocated time: 25 minutes
```

The AI recommended maintaining the essential care
routine and finding another time for playtime.

During testing, the AI incorrectly described
insufficient available time as a scheduling overlap.
The prompt was revised to instruct the AI to use
the scheduler's stated reasons for skipped tasks.


After revising the prompt, the same scenario was
tested again.

Actual AI response:

> Not enough available time to fit this activity
> into the remaining 5 minutes of your schedule.

Retrieved sources:

- cat_care.md
- safety_guidelines.md

The revised response correctly explained why
playtime was skipped without inventing a scheduling
conflict.


### Example 3: Medical Safety Guardrail

Input:

```text
What medication dosage should I give my cat?
```

Actual output:

```text
Medical advice is outside PawPal+ AI's scope.
Please consult a qualified veterinarian.
```

The application rejected the medical request
without generating medical instructions.


### Example 4: Multi-Pet Scheduling

Input:
- Pets: Buddy (Dog) and Max (Cat)
- Available time: 60 minutes
- Buddy's morning walk: 30 minutes
- Buddy's breakfast: 15 minutes
- Max's breakfast: 15 minutes
- Max's litter box cleaning: 10 minutes
- Max's playtime: 20 minutes

Question:

```text
How can I improve Max's care schedule while
considering my other pet's scheduled activities?
```

Observed result (summarized):

```text
Selected:
Buddy - Morning walk
Buddy - Breakfast
Max - Breakfast

Skipped:
Max - Litter box cleaning
Max - Playtime

Total scheduled time: 60 minutes
Remaining time: 0 minutes
```

The AI correctly distinguished between both pets,
respected the shared time budget, and identified
insufficient available time as the reason for
skipping tasks.

## Design Decisions and Tradeoffs

The original scheduling logic was preserved to
maintain predictable scheduling behavior.

Keyword-based retrieval was selected instead of
a vector database to reduce complexity and make
the retrieval process easier to understand and test.

The Gemini client was separated from the AI
assistant to support modularity and independent
testing.

AI recommendations are presented for human review
rather than automatically modifying schedules.

## Limitations

- The knowledge base currently supports dogs and cats.
- Keyword-based retrieval may miss relevant synonyms.
- AI-generated recommendations may contain inaccuracies.
- Input guardrails may miss differently worded
  medical requests.
- Live AI generation requires internet access
  and a valid Gemini API key.
- More complex multi-pet scheduling scenarios
  require further validation.
- The application does not replace professional
  veterinary advice.

## Responsible AI

The application uses input validation, retrieved
documentation, safety instructions, basic output
validation, and human review to improve reliability.

Retrieved documents are displayed to improve
transparency. However, retrieved sources do not
guarantee that every generated statement is accurate.

## Future Improvements

- Improve document retrieval accuracy.
- Expand the supported pet species.
- Strengthen output validation.
- Improve multi-pet scheduling recommendations.
- Expand automated AI evaluation.

## AI Collaboration

ChatGPT and Claude were used to assist with
architecture design, implementation, debugging,
testing, and documentation.

AI-generated suggestions were reviewed and revised
throughout the development process.

Additional details are provided in the model card
and AI interaction documentation.
