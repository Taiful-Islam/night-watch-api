# Night Watch

Real-time rule engine for Byte City Bank (RUET CSE Fest 2K27, Mission 01).

## Run
    pip install -r requirements.txt
    uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 1

## Test against Night 0
    python replay_night0.py http://localhost:8000

## Start here
Open `STEPS.md` and give Step 1 to your coding agent (Claude Code / Cursor). `CLAUDE.md` and `SPEC.md` are read as context.

## Assumptions
- A missing `config.gap_timeout_ms` sequence is skipped after the session's configured timeout; one late copy of a skipped sequence returns `409 STALE_SEQ`.
- Unknown rule keywords read as missing facts, and unsupported spoken rule text is rejected as `422 COMPILATION_FAILED` unless the optional LLM compiler can validate it.
- History keeps all valid, non-duplicate events in sequence order, including events whose decisions were HOLD or DECLINE.
- The in-memory state is intentionally isolated per process; exactly one uvicorn worker is required.
