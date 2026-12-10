# Night Watch: project instructions

You are a senior backend engineer building the "Night Watch" rule-engine service
(FastAPI, Python 3.11, ONE uvicorn worker, in-memory state, one asyncio lock per session).

- `SPEC.md` is the full spec. The files in `docs/` (PDFs + Night 0 JSON) are the source of truth; if they disagree, docs win.
- `STEPS.md` has 5 steps. I will give them one at a time. Finish each step fully, run its tests, and report before the next.
- Unspecified behavior: choose the simplest reading, isolate it in one function, list it under "Assumptions" in README.md.
- Never commit secrets. `ANTHROPIC_API_KEY` comes from the environment.
