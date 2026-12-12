# Writing examples

This file is a stub awaiting Raimis Boss's own passages. Earlier third-party and AI-drafted examples were removed so no model mistakes synthetic prose for Raimis's voice.

## What to add

Start with **three real before-and-after edits** that reveal distinct editorial decisions (cap this file around 3–5 diverse pairs so examples guide voice without bloating context):

1. A **client email** you shortened.
2. A **technical passage** where you restored a qualification or scope limit.
3. A **Lithuanian passage** you rewrote because the original sounded translated.

Use your actual sent or published wording as **After**, pair it with the raw notes or initial draft as **Before**, and add one sentence explaining the choice. Where an after-passage uses a personal story, the before-passage must contain the raw notes it came from, so the pair shows editing rather than inventing.

**Keep a held-out test set separate:** hold six other real pieces aside (not added here or to `samples/`) for the blind A/B benchmark in [tests/eval-prompts.md](tests/eval-prompts.md) so you test generalisation rather than prompt recall.

```markdown
## <Short label for the edit choice>

**Format:** <article | LinkedIn | YouTube | email | ebook>
**Language:** <EN | LT>

**Before (raw notes or original draft)**

> ...

**After (approved prose)**

> ...

**Why:** <one sentence explaining the cut, rhythm or stance choice>
```

---

## Checker demonstration (synthetic text – not an author voice sample)

The snippet below is synthetic test text created solely to show how `scripts/check-prose.py` separates objective house-style errors from editorial suggestions. Do not treat it as an example of Raimis Boss's writing voice.

**Input (`python3 scripts/check-prose.py -`):**

```markdown
The organization will leverage the new policy from Monday.
```

**Output (exit code `1`):**

```text
<stdin>:1: [error] US -ize/-yze spelling 'organization'
<stdin>:1: [review] flagged expression – review in context (keep precise uses such as 'financial leverage') (matched: 'leverage')

Summary: 1 objective error(s), 1 editorial review hint(s).
```

**Why the two outcomes are treated differently:**

- **`[error]` exits `1` by default** because `organization` is an unambiguous mechanical violation of the British `-ise` rule in unquoted prose.
- **`[review]` exits `0` by default** (and `1` only with `--strict`) because words such as `leverage` depend on context and meaning: metaphorical uses (`leverage the policy`) should be replaced with plain English (`use the policy`), whereas domain-precise uses (`financial leverage`) should stay.

A passing run (`exit 0`) establishes only that the implemented checks passed, not that facts, meaning or editorial quality are sound.
