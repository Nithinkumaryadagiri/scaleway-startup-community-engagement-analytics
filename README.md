# Scaleway Startup Community Engagement Analytics

Analyses synthetic webinars, workshops and community events, measures attendance and repeat engagement by topic, and ranks happy active startups as candidates for testimonials and success stories with consent noted.

> Synthetic learning project: built in December 2026 with invented data to practise the skills in a startup programme internship description. It is not production software, uses no real company or customer data, and makes no claim of employer deployment.

## What it does

- Applies transparent, deterministic rules that a reviewer can read and challenge.
- Prints a short report that supports a human decision rather than replacing it.
- Keeps thresholds in one place so process improvement ideas are easy to test.

## Architecture

```mermaid
flowchart LR
    N0["Events and attendance"] --> N1["Engagement scoring"] --> N2["Topic insight"] --> N3["Story candidates"]
```

See ARCHITECTURE.md for design notes, data flow, failure handling and extension ideas.

## Run

```bash
python3 main.py
python3 -m unittest -v
```

## Files

- main.py: core logic and a small synthetic sample run.
- test_main.py: three unit tests covering the main paths.
- config.json: documented thresholds and project settings.
- ARCHITECTURE.md: design, monitoring and process improvement notes.
