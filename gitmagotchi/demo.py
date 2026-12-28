"""Sample cards that need no token."""

from datetime import datetime, timedelta

from .card import render
from .github import Activity
from .pet import raise_pet
from .species import SPECIES


def demo_activity(commits, idle, today):
    days = {today - timedelta(days=i): 2 for i in range(idle, idle + 5)}
    return Activity("demo", commits, 0, 0, 0, 0, days)


def write_demo(folder, today):
    folder.mkdir(parents=True, exist_ok=True)
    birth = today - timedelta(days=100)
    cases = [(key, info["languages"][0] if info["languages"] else None, 300, 0)
             for key, info in SPECIES.items()]
    cases += [("egg", "Python", 0, 0), ("baby", "Python", 20, 0), ("kid", "Python", 80, 2),
              ("teen", "Python", 300, 0), ("adult", "Python", 700, 0), ("sick", "Go", 80, 9), ("fainted", "Rust", 80, 20)]
    for name, language, commits, idle in cases:
        pet = raise_pet(demo_activity(commits, idle, today), birth, today, language)
        (folder / f"{name}.svg").write_text(render(pet), encoding="utf-8")
    stamp = datetime.now().timestamp()  # keeps the browser from showing cached images
    images = "".join(f'<img src="{name}.svg?v={stamp}" alt="{name}">' for name, *_ in cases)
    (folder / "preview.html").write_text(
        '<!doctype html><meta charset="utf-8"><title>GitMagotchi preview</title>'
        '<body style="display:flex;flex-wrap:wrap;gap:12px">' + images,
        encoding="utf-8",
    )
    print(f"wrote {len(cases)} previews to {folder}/preview.html")
