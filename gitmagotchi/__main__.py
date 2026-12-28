"""Command line entry point: python3 -m gitmagotchi"""

import argparse
import os
import sys
import urllib.error
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from .card import render
from .demo import write_demo
from .github import LANGUAGE_QUERY, fetch_activity, graphql, main_language
from .pet import raise_pet


def main():
    parser = argparse.ArgumentParser(prog="gitmagotchi", description="Render your GitMagotchi.")
    parser.add_argument("--output", default="pet.svg", type=Path)
    parser.add_argument("--demo", action="store_true", help="render samples without a token")
    args = parser.parse_args()

    tz = ZoneInfo(os.environ.get("PET_TZ") or "Asia/Seoul")
    today = datetime.now(tz).date()
    if args.demo:
        write_demo(Path("demo"), today)
        return

    token = os.environ.get("GITMAGOTCHI_PAT")
    if not token:
        sys.exit("GITMAGOTCHI_PAT is not set (use --demo to preview without one)")
    birth_text = os.environ.get("BIRTH_DATE")
    if not birth_text:
        sys.exit("BIRTH_DATE is not set (YYYY-MM-DD)")
    birth = date.fromisoformat(birth_text)
    if birth > today:
        sys.exit("BIRTH_DATE is in the future")

    # On failure, exit without touching the previous SVG
    try:
        activity = fetch_activity(token, birth, today, tz)
        language = os.environ.get("PET_LANGUAGE") or main_language(
            graphql(token, {}, LANGUAGE_QUERY))
    except (urllib.error.URLError, RuntimeError) as error:
        sys.exit(f"could not fetch activity: {error}")

    pet = raise_pet(activity, birth, today, language)
    args.output.write_text(render(pet), encoding="utf-8")
    print(f"{pet.species} / {pet.stage} / {pet.mood} / {pet.xp} XP -> {args.output}")


if __name__ == "__main__":
    main()
