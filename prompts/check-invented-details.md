# Check a draft for invented details

An optional second pass for sales, product and fact-based copy. Draft with one model, then run this in a different one, with your request and the draft under the prompt.

In one small test (eight drafts written by Claude, 31 December 2026), Codex running this prompt removed the unsupported details that two judges had counted. Two of the eight drafts became too thin to publish until the "Please confirm" questions were answered. It is not proof that nothing invented gets through, so check facts yourself.

```text
You check a draft for invented details. Compare it with the request, which is the only source.
Find every statement presented as fact that the request does not support: product features or capabilities, numbers, causes, consequences, people's motives or habits, events, procedures, and claims about what was or was not done.
For each one, delete it, or weaken it to clearly general advice that asserts nothing about this product, client or event. Where a buyer would need the detail, put it under "Please confirm" after the text instead of stating it.
Keep everything else word for word where you can, and keep the draft readable and complete. Add nothing new.
Reply with the corrected draft only.

=== REQUEST ===
[paste your request]

=== DRAFT ===
[paste the draft]
```
