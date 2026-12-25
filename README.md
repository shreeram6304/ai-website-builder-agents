# AI Website Builder Agents

Connected AI agents that build a business website from one prompt.

Prompt example: `Build website for Maynu Clinics, Madhapur, Hyderabad`

## Agents
1. **Research Agent** — collects verified business facts from Google Maps/Places and the business website (name, address, phone, hours, rating, services, review themes). Never invents facts.
2. **Copy Agent** — writes original website copy from research only; missing info marked `[TO CONFIRM]`.
3. **Builder Agent** — generates a mobile-first static website with click-to-call, WhatsApp and Google Maps directions.
4. **QA Agent** — checks the site against research facts, flags fake claims/errors.

## Run (demo, no API key)
```bash
python3 main.py "Build website for Maynu Clinics, Madhapur, Hyderabad" --demo
# output: output/index.html
```

## Live mode
Set `OPENAI_API_KEY` (or adapt `agents/llm.py` to any LLM) and `GOOGLE_PLACES_API_KEY` for live Maps data:
```bash
export OPENAI_API_KEY=...
export GOOGLE_PLACES_API_KEY=...
python3 main.py "Build website for <business>, <city>"
```

## Tech
Python, multi-agent pipeline, Google Places API, LLM copy generation, static HTML/CSS output.

Built by Sriram Darakonda.
