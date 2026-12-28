"""Game rules: turns activity into XP, growth stage and mood."""

from dataclasses import dataclass
from datetime import timedelta

from .species import SPECIES


# XP per contribution type
XP_COMMIT = 10
XP_PR = 30
XP_REVIEW = 20
XP_ISSUE = 10
XP_PRIVATE = 5  # private contributions come without a type

# (minimum XP, stage key, label)
STAGES = [
    (0, "egg", "알"),
    (100, "baby", "베이비"),
    (500, "kid", "키즈"),
    (2000, "teen", "청소년"),
    (6000, "adult", "어른"),
]

# (maximum idle days, mood key, message)
MOODS = [
    (0, "happy", "오늘 밥 잘 먹었어요!"),
    (2, "normal", "슬슬 간식이 생각나요."),
    (6, "hungry", "배고파요... 커밋 주세요."),
    (13, "sick", "몸이 안 좋아요..."),
    (None, "fainted", "기절했어요. 커밋으로 깨워주세요."),
]


@dataclass
class Pet:
    login: str
    xp: int
    stage: str
    stage_label: str
    progress: float  # 0..1 towards the next stage
    next_xp: int | None
    mood: str
    message: str
    fullness: int  # 0..100
    happiness: int  # 0..100
    age: int
    streak: int
    species: str = "basic"
    language: str | None = None


def species_of(language):
    wanted = (language or "").casefold()
    return next(
        (key for key, info in SPECIES.items()
         if wanted in (name.casefold() for name in info["languages"])),
        "basic",
    )


def raise_pet(activity, birth, today, language=None):
    xp = (activity.commits * XP_COMMIT + activity.prs * XP_PR
          + activity.reviews * XP_REVIEW + activity.issues * XP_ISSUE
          + activity.private * XP_PRIVATE)

    index = max(i for i, (minimum, _, _) in enumerate(STAGES) if xp >= minimum)
    minimum, stage, stage_label = STAGES[index]
    if index + 1 < len(STAGES):
        next_xp = STAGES[index + 1][0]
        progress = (xp - minimum) / (next_xp - minimum)
    else:
        next_xp, progress = None, 1.0

    active = sorted(d for d, count in activity.days.items() if count > 0)
    idle = (today - (active[-1] if active else birth)).days
    mood, message = next(
        (key, text) for limit, key, text in MOODS if limit is None or idle <= limit
    )

    recent = sum(1 for d in active if (today - d).days < 7)

    # today still counts as alive for the streak until the day is over
    cursor = today if activity.days.get(today, 0) > 0 else today - timedelta(days=1)
    streak = 0
    while activity.days.get(cursor, 0) > 0:
        streak += 1
        cursor -= timedelta(days=1)

    return Pet(
        login=activity.login,
        xp=xp,
        stage=stage,
        stage_label=stage_label,
        progress=progress,
        next_xp=next_xp,
        mood=mood,
        message=message,
        fullness=max(0, 100 - idle * 100 // 14),
        happiness=min(100, recent * 20),
        age=(today - birth).days,
        streak=streak,
        species=species_of(language),
        language=language,
    )
