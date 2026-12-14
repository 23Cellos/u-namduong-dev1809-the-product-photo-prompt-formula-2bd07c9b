from pathlib import Path

ENTRY = """FORMULA: [PRODUCT] on [SURFACE], centered, filling 70% of frame height in 4:5 portrait, copy space above. BACKGROUND: seamless [COLOR] cyclorama, no horizon. ANGLE: slight three-quarter, camera 20° above center, front squared to lens. LENS: 85mm f/8, focus on front face, front-to-back sharp. LIGHTING: 120cm softbox at 45° camera-left, 5500K; white fill card camera-right; thin rim strip behind, lifting dark edges. STYLE: catalog hero, soft contact shadow grounding it, true color, crisp texture, unclipped highlights; no hands, props or text.
EXAMPLE: Matte terracotta hand-thrown espresso cup, handle at four o'clock, speckled glaze, dark coffee catching a softbox reflection, on an unglazed stone saucer against a warm-ivory sweep; soft contact shadow beneath."""


_OUTPUT_CANDIDATES = (Path("/output/entry.txt"), Path("entry.txt"))


def _check_limits() -> None:
    # Guard the published gates (1-780 characters, under 120 words) so a
    # future edit to ENTRY fails loudly instead of publishing an invalid entry.
    if not 1 <= len(ENTRY) <= 780 or len(ENTRY.split()) >= 120:
        raise ValueError(
            f"ENTRY is {len(ENTRY)} chars / {len(ENTRY.split())} words; "
            "must be 1-780 chars and under 120 words"
        )


def _write_entry() -> Path:
    last_error: OSError | None = None
    for path in _OUTPUT_CANDIDATES:
        try:
            path.write_text(ENTRY, encoding="utf-8")
        except OSError as exc:
            last_error = exc
        else:
            return path
    tried = ", ".join(str(p) for p in _OUTPUT_CANDIDATES)
    raise OSError(f"Could not write entry to any of: {tried}") from last_error


def main() -> None:
    _check_limits()
    _write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
