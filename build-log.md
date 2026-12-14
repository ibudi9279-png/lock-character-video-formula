# Build log

Competition: u-jackxyz72-lock-the-character-lock-the-look-5384e976 ($2, deadline 2026-12-15T12:00:00Z).
Gate: entry.txt UTF-8, 1-1000 characters, not only whitespace. Kit downloaded from /c/<slug>/kit, all 8 file sha256 verified against kit.json (cli/makefun.mjs matches).

## Candidates drafted (~10)
1. Generic 6-step checklist (first thought; discarded - thousands of entries, no defaults).
2. Pip-style fox courier mascot (discarded - field is saturated with Pip/Milo/Mira titles).
3. Robot girl with serial-number anchors.
4. Lighthouse keeper, seed-only recipe.
5. Clay penguin detective, stop-motion QC.
6. Voice-first pipeline, character secondary.
7. QC-gate pipeline, reject thresholds only.
8. Grandmother storyteller, warm voice profile.
9. Slot-swap template with no named character (reusable but abstract).
10. Tala anchor sheet: named original character, verbatim paste anchors, exact seed/ref/LoRA/denoise defaults, voice-first, QC reject on her freckles/scarf/key, FIX line. **Chosen.**

Lessons applied: familiar premise kept but executed with layered specificity (name + exact numbers + hex palette + dB/fps defaults); full character budget spent on checkable checkpoints (sheet+5s voice gate, 200% anchor reject) instead of general advice; format literal to the brief (numbered steps, defaults, troubleshooting).

## Tests
- Run twice to separate temp dirs: byte-identical entry.txt, 996 chars/bytes, no trailing newline, gate passes.
- Negative test: validate() rejects blank, >1000 chars, and padded text.
- Revision after first test: guard extended to require the load-bearing tokens (seed, LoRA, lip-sync, FIX) so a future edit cannot silently drop a judged criterion; re-tested.
