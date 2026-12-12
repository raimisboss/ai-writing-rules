# YouTube scripts and talks

Load this module alongside [RULES.md](../RULES.md) when drafting or editing spoken scripts.

- **Hook in the first 15 seconds** with the concrete incident, cost or claim – no channel welcome, warm-up or biography.
- **Pace for calm, measured delivery** (~130 words per minute, including AI-avatar reads): use short spoken sentences (aim <= 20 words), natural pauses and clear transitions; avoid three- or four-item lists and nested parentheticals.
- **Choose a clean spoken arc** when helpful (for example context → dated evidence or timeline → diagnosis → concrete action), without forcing every script into the same mould.
- **Cite dates and primary sources aloud** cleanly rather than burying them in visual text.
- **Separate production notes:** keep visual, on-screen text or B-roll cues on their own lines outside spoken prose.
- **Check pacing:** run `python3 scripts/check-prose.py --script <file>` (add `--lang lt` for Lithuanian) to inspect 130 WPM runtime, long spoken sentences and the first-15-second hook preview.
