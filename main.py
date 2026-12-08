from pathlib import Path


SENTENCE = "Show progress toward the next badge beside a one-tap daily check-in on each profile, so users see each check-in move them closer to minting it and return tomorrow."
REPOSITORY_ROOT = Path(__file__).resolve().parent
OUTPUT_DIRECTORY = Path("/output")

if not OUTPUT_DIRECTORY.exists():
    OUTPUT_DIRECTORY = REPOSITORY_ROOT / "output"

OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
(OUTPUT_DIRECTORY / "entry.txt").write_text(SENTENCE, encoding="utf-8")
