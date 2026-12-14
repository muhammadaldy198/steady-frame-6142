"""Write the make.fun entry text to OUTPUT_DIR/entry.txt and print it."""
import os
from pathlib import Path

ENTRY_TEXT = (
    "1 LOCK THE CHARACTER: 5 anchors, e.g. Mira: freckle by left eye, teal bob, yellow coat #F2C230, 3 heads tall, red kite. Sheet: front, side, back, 6 expressions, 4 poses. LoRA (20 crops) or image reference, weight 0.8. Same seed and sheet each shot.\n"
    "2 EVERY SHOT: [CHARACTER: paste anchors][ACTION: one][EXPRESSION][CAMERA][LIGHTING][BACKGROUND: saved plate][STYLE]. Negative: new outfit, other hair, extra fingers. 3-5 s shots, each from the last frame before. Anchor off sheet? Regenerate.\n"
    "3 ONE VOICE: voice ID (girl, 10, bright, mid-high, 150 words/min), stability 0.6, 0.3 s gaps. Lip-sync close-ups after picture lock. Ambience per place, music 10 dB under voice, SFX on action, -14 LUFS.\n"
    "4 POLISH in order: deflicker, fix faces, interpolate to 24 fps, upscale 2x. Export H.264 1080p 12 Mbps, AAC 192k.\n"
    "5 IF IT BREAKS: drift -> reference 0.9; outfit -> repaste anchors; voice -> stability 0.75; lips late -> shift audio; flicker -> denoise 0.35."
)


def write_entry(output_dir=None):
    """Write ENTRY_TEXT to <output_dir>/entry.txt and return the path."""
    out = Path(output_dir or os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    path = out / "entry.txt"
    path.write_text(ENTRY_TEXT, encoding="utf-8")
    return path


if __name__ == "__main__":
    write_entry()
    print(ENTRY_TEXT)
