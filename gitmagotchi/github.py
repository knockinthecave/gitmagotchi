"""Reads contributions and languages from the GitHub GraphQL API."""

import json
import urllib.request
from collections import Counter
from dataclasses import dataclass
from datetime import date, datetime, timedelta


API_URL = "https://api.github.com/graphql"

QUERY = """
query($from: DateTime!, $to: DateTime!) {
  viewer {
    login
    contributionsCollection(from: $from, to: $to) {
      totalCommitContributions
      totalPullRequestContributions
      totalPullRequestReviewContributions
      totalIssueContributions
      restrictedContributionsCount
      contributionCalendar {
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""

# Commits of the last year, grouped by repository, decide the main language
LANGUAGE_QUERY = """
query {
  viewer {
    contributionsCollection {
      commitContributionsByRepository(maxRepositories: 100) {
        contributions { totalCount }
        repository { primaryLanguage { name } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false,
                 orderBy: {field: PUSHED_AT, direction: DESC}) {
      nodes { primaryLanguage { name } }
    }
  }
}
"""


@dataclass
class Activity:
    login: str
    commits: int
    prs: int
    reviews: int
    issues: int
    private: int
    days: dict  # date -> contribution count


def graphql(token, variables, query=QUERY):
    request = urllib.request.Request(
        API_URL,
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "gitmagotchi"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        body = json.load(response)
    if body.get("errors"):
        messages = "; ".join(e.get("message", "?") for e in body["errors"])
        raise RuntimeError(f"GitHub API error: {messages}")
    return body["data"]["viewer"]


def fetch_activity(token, birth, today, tz):
    total = Activity("", 0, 0, 0, 0, 0, {})
    start = birth
    while start <= today:
        # the API rejects ranges longer than one year
        end = min(start + timedelta(days=364), today)
        viewer = graphql(token, {
            "from": datetime(start.year, start.month, start.day, tzinfo=tz).isoformat(),
            "to": datetime(end.year, end.month, end.day, 23, 59, 59, tzinfo=tz).isoformat(),
        })
        c = viewer["contributionsCollection"]
        total.login = viewer["login"]
        total.commits += c["totalCommitContributions"]
        total.prs += c["totalPullRequestContributions"]
        total.reviews += c["totalPullRequestReviewContributions"]
        total.issues += c["totalIssueContributions"]
        total.private += c["restrictedContributionsCount"]
        for week in c["contributionCalendar"]["weeks"]:
            for day in week["contributionDays"]:
                d = date.fromisoformat(day["date"])
                if birth <= d <= today:
                    total.days[d] = day["contributionCount"]
        start = end + timedelta(days=1)
    return total


def main_language(viewer):
    """Most committed-to language; falls back to the most common owned repo language."""
    weights = Counter()
    for item in viewer["contributionsCollection"]["commitContributionsByRepository"]:
        language = item["repository"]["primaryLanguage"]
        if language:
            weights[language["name"]] += item["contributions"]["totalCount"]
    if not weights:
        weights.update(
            repo["primaryLanguage"]["name"]
            for repo in viewer["repositories"]["nodes"] if repo["primaryLanguage"]
        )
    # ties go to the alphabetically first name so the pet doesn't flip between runs
    return min(weights, key=lambda name: (-weights[name], name)) if weights else None
