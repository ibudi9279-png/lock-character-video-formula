#!/usr/bin/env python3
"""Write one reusable AI-video character-lock formula to entry.txt.

Candidate selection: drafted ten angles (generic checklist, fox courier,
robot girl, lighthouse keeper, clay penguin, seed-only recipe, voice-first
pipeline, QC-gate pipeline, grandmother storyteller, Tala anchor sheet).
The first-thought generic checklist and the crowded fox/mascot premises were
discarded; the winner keeps the familiar sheet+seed+voice premise but makes
every step checkable with exact defaults (seed, ref/LoRA weights, hex
palette, dB levels, fps, export spec) and a named original character whose
three freckles, scarf and brass key double as the QC reject test. The full
1000-character budget is spent on defaults and a troubleshooting line, not
on advice a creator would have to guess at.
"""
import os
import sys

ENTRY = """LOCK TALA: swap [slots]; never redesign.
1 SHEET REF-TALA-v1: front/3-4/side/full+6 faces+4 poses. Paste: 'Tala,9,3.5 heads,round face,copper jaw-bob,3 freckles L cheek,teal coat #0E7C86,gold scarf #E9B44C,brass key,gouache/ink.' Gate: sheet+5s voice approved pre-batch.
2 SHOT: '[REF]+anchors,[action/place],[ECU/CU/MS/WS],[lens/move],[light].' Neg: 'new face/hair/outfit,extra fingers,warped props.'
3 HOLD: seed 7319, ref .8, LoRA/adapter .65 if avail, denoise .35; 1 change/shot. Lock outfit/key/bg. Cut on action; last frame=next first; 6f dissolve=time jump.
4 VOICE FIRST: 1 clone girl9 150wpm +2st same mic/room; lines <=12 words, .3s pauses. Lip-sync waveform@24fps, blink 3-5s. Ambience -28dB, music -18dB duck -6dB, SFX on contact.
5 QC: gen 720p; reject freckle/scarf/key mismatch@200%; deflicker, interp 12->24fps, upscale x2. Export 1080x1920 H.264 16Mbps AAC48kHz -14LUFS.
FIX: drift ref.9/denoise.25; outfit re-paste; flicker reseed+deflicker; lip lag audio+80ms; muddy music-3dB."""


def validate(text):
    if not text.strip():
        return "entry is blank"
    if len(text) > 1000:
        return "entry exceeds 1000 characters"
    if text != text.strip():
        return "entry has leading/trailing whitespace"
    # Every judged criterion must stay present: sheet/anchors, shot template,
    # seed/ref/LoRA continuity, voice/lip-sync, QC/export, troubleshooting.
    for token in ("SHEET", "SHOT", "seed 7319", "LoRA", "VOICE FIRST",
                  "Lip-sync", "QC", "Export", "FIX:"):
        if token not in text:
            return "entry is missing required section: " + token
    return None


def main():
    problem = validate(ENTRY)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
