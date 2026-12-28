import sys
import unittest
import xml.dom.minidom
from datetime import date, timedelta
from pathlib import Path
from unittest import mock
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from gitmagotchi import card, github, pet as rules, species

TODAY = date(2026, 6, 30)
BIRTH = date(2026, 1, 1)


def activity(days=None, **counts):
    values = dict(commits=0, prs=0, reviews=0, issues=0, private=0)
    values.update(counts)
    return github.Activity("tester", days=days or {}, **values)


class RaisePetTest(unittest.TestCase):
    def test_xp_is_weighted_by_type(self):
        pet = rules.raise_pet(activity(commits=1, prs=1, reviews=1, issues=1, private=1), BIRTH, TODAY)
        self.assertEqual(pet.xp, 75)

    def test_stage_boundaries(self):
        for commits, stage in [(9, "egg"), (10, "baby"), (50, "kid"), (200, "teen"), (600, "adult")]:
            self.assertEqual(rules.raise_pet(activity(commits=commits), BIRTH, TODAY).stage, stage)

    def test_mood_follows_idle_days(self):
        cases = [(0, "happy"), (2, "normal"), (3, "hungry"), (7, "sick"), (14, "fainted")]
        for idle, mood in cases:
            days = {TODAY - timedelta(days=idle): 1}
            self.assertEqual(rules.raise_pet(activity(days), BIRTH, TODAY).mood, mood)

    def test_newborn_without_activity_is_not_fainted(self):
        self.assertEqual(rules.raise_pet(activity(), TODAY, TODAY).mood, "happy")

    def test_streak_survives_an_unfinished_today(self):
        days = {TODAY - timedelta(days=i): 1 for i in (1, 2, 3)}
        self.assertEqual(rules.raise_pet(activity(days), BIRTH, TODAY).streak, 3)


class FetchTest(unittest.TestCase):
    def test_long_history_is_split_into_years(self):
        viewer = {"login": "tester", "contributionsCollection": {
            "totalCommitContributions": 1, "totalPullRequestContributions": 0,
            "totalPullRequestReviewContributions": 0, "totalIssueContributions": 0,
            "restrictedContributionsCount": 0, "contributionCalendar": {"weeks": []}}}
        with mock.patch.object(github, "graphql", return_value=viewer) as api:
            result = github.fetch_activity("t", date(2024, 1, 1), TODAY, ZoneInfo("Asia/Seoul"))
        self.assertEqual(api.call_count, 3)
        self.assertEqual(result.commits, 3)


def language_data(commits=(), owned=()):
    def repo(name):
        return {"primaryLanguage": {"name": name} if name else None}
    return {
        "contributionsCollection": {"commitContributionsByRepository": [
            {"contributions": {"totalCount": n}, "repository": repo(name)} for name, n in commits]},
        "repositories": {"nodes": [repo(name) for name in owned]},
    }


class LanguageTest(unittest.TestCase):
    def test_commits_are_summed_per_language(self):
        data = language_data([("Go", 5), ("Python", 3), ("Python", 3), (None, 99)], ["Rust"])
        self.assertEqual(github.main_language(data), "Python")

    def test_falls_back_to_owned_repositories(self):
        self.assertEqual(github.main_language(language_data(owned=["Go", None, "Go", "C"])), "Go")
        self.assertIsNone(github.main_language(language_data()))

    def test_species_follows_language(self):
        self.assertEqual(rules.species_of("Python"), "sprout")
        for language, species in [("Go", "propeller"), ("Java", "coffee"), ("Kotlin", "crown"),
                                  ("Dockerfile", "box"), ("PHP", "party")]:
            self.assertEqual(rules.species_of(language), species)
        self.assertEqual(rules.species_of("shell"), "headphones")
        self.assertEqual(rules.species_of("COBOL"), "basic")
        self.assertEqual(rules.species_of(None), "basic")


class RenderTest(unittest.TestCase):
    def test_every_species_stage_and_mood_is_valid_xml(self):
        for animal in species.SPECIES:
            for _, stage, _ in rules.STAGES:
                for mood, _ in [(key, text) for _, key, text in rules.MOODS]:
                    pet = rules.Pet("<a&b>", 0, stage, "x", 0.5, 100, mood, "m", 50, 50, 1, 0,
                                animal, "<c>")
                    xml.dom.minidom.parseString(card.render(pet))

    def test_sprites_are_fourteen_by_twelve(self):
        for rows in [species.EGG, species.HAMSTER]:
            self.assertEqual([len(row) for row in rows], [14] * 12)
        for info in species.SPECIES.values():
            self.assertIn([len(row) for row in info["hat"]], ([], [6] * 3))


if __name__ == "__main__":
    unittest.main()
