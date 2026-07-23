"""GitHub API client for fetching PR data."""

import os
import re
import sys
from urllib.parse import urlparse

import requests

GITHUB_API_BASE = 'https://api.github.com'


def parse_pr_url(url: str) -> tuple[str, str, int]:
    """Extract (owner, repo, pull_number) from a GitHub PR URL.

    Supports:
        https://github.com/curl/curl/pull/22370
        https://github.com/curl/curl/pull/22370/
        https://github.com/curl/curl/pull/22370/files
        https://github.com/curl/curl/pull/22370/commits/abc123
    """
    parsed = urlparse(url)
    path = parsed.path.rstrip('/')
    m = re.match(r'^/([^/]+)/([^/]+)/pull/(\d+)', path)
    if not m:
        raise ValueError(f'Invalid GitHub PR URL: {url}')
    return m.group(1), m.group(2), int(m.group(3))


def _headers() -> dict[str, str]:
    """Build request headers, optionally including auth token."""
    h = {'Accept': 'application/vnd.github+json'}
    token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
    if token:
        h['Authorization'] = f'Bearer {token}'
    return h


def _get(url: str) -> dict | list:
    """Send a GET request to the GitHub API."""
    resp = requests.get(url, headers=_headers(), timeout=30)
    resp.raise_for_status()
    return resp.json()


def _get_all_pages(url: str, label: str = 'items') -> list:
    """Fetch all pages of a paginated GitHub API endpoint with progress."""
    results = []
    page = 1
    while True:
        paginated = f'{url}?page={page}&per_page=100'
        resp = requests.get(paginated, headers=_headers(), timeout=30)
        resp.raise_for_status()
        data = resp.json()
        if not data:
            break
        if isinstance(data, list):
            results.extend(data)
            print(
                f'\r  Fetching {label}... page {page} ({len(results)} so far)',
                end='',
                file=sys.stderr,
            )
        else:
            results.append(data)
            break
        if len(data) < 100:
            break
        page += 1
    if results:
        print(f'\r  Fetched {len(results)} {label}.          ', file=sys.stderr)
    return results


def get_pr_info(owner: str, repo: str, pr_number: int) -> dict:
    """Fetch pull request metadata."""
    url = f'{GITHUB_API_BASE}/repos/{owner}/{repo}/pulls/{pr_number}'
    return _get(url)


def get_reviews(owner: str, repo: str, pr_number: int) -> list[dict]:
    """Fetch all reviews on a PR."""
    url = f'{GITHUB_API_BASE}/repos/{owner}/{repo}/pulls/{pr_number}/reviews'
    return _get_all_pages(url, label='reviews')


def get_review_comments(owner: str, repo: str, pr_number: int) -> list[dict]:
    """Fetch all inline review comments on a PR."""
    url = f'{GITHUB_API_BASE}/repos/{owner}/{repo}/pulls/{pr_number}/comments'
    return _get_all_pages(url, label='comments')


def get_issue_comments(owner: str, repo: str, pr_number: int) -> list[dict]:
    """Fetch all PR conversation comments (issue comments).

    These are general discussion comments not tied to specific code lines,
    including author replies to review threads. Distinct from inline review
    comments and formal review submissions.
    """
    url = f'{GITHUB_API_BASE}/repos/{owner}/{repo}/issues/{pr_number}/comments'
    return _get_all_pages(url, label='issue comments')


def get_diff(owner: str, repo: str, pr_number: int) -> str:
    """Fetch the raw diff of a PR (useful for context)."""
    url = f'https://patch-diff.githubusercontent.com/raw/{owner}/{repo}/pull/{pr_number}.diff'
    resp = requests.get(url, headers=_headers(), timeout=30)
    resp.raise_for_status()
    return resp.text
