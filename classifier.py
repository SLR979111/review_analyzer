"""Classify review comments into categories using keyword matching.

To customize classification, edit the KEYWORDS dict below.
Each category maps to a list of case-insensitive keyword substrings.
The first matching category wins.
"""

import re
from enum import Enum


class Category(Enum):
    BUG = ('Bug', '🐛')
    STYLE = ('Style', '🎨')
    NAMING = ('Naming', '🏷️')
    PERFORMANCE = ('Performance', '⚡')
    DESIGN = ('Design', '🏗️')
    TESTING = ('Testing', '🧪')
    DOCUMENTATION = ('Documentation', '📝')
    OTHER = ('Other', '💬')

    @property
    def label(self) -> str:
        return self.value[0]

    @property
    def icon(self) -> str:
        return self.value[1]


# ── Classification keywords ──────────────────────────────────────
# Edit this dict to customise classification rules.
# Each value is a list of lowercase keyword substrings.
# Order = priority (Bug checked first, Naming last).

KEYWORDS: dict[str, list[str]] = {
    'Bug': [
        'bug',
        'crash',
        'null',
        'overflow',
        'wrong',
        'incorrect',
        'missing',
        'should',
        'must',
        'need',
    ],
    'Style': [
        'nit',
        'indent',
        'space',
        'format',
        'whitespace',
    ],
    'Performance': [
        'cache',
        'slow',
        'performance',
        'alloc',
        'memory',
    ],
    'Testing': [
        'test',
        'unit',
        'coverage',
        'verify',
    ],
    'Design': [
        'refactor',
        'interface',
        'api',
        'architecture',
    ],
    'Naming': [
        'rename',
        'naming',
        'name',
    ],
    'Documentation': [
        'doc',
        'document',
        'readme',
        'comment',
        'manual',
        'help text',
    ],
}

# Map category name string → Category enum member
_CAT_MAP: dict[str, Category] = {cat.label: cat for cat in Category}


def classify(text: str) -> Category:
    """Classify a comment into the first matching category."""
    lower = text.lower()
    for cat_name, keywords in KEYWORDS.items():
        for kw in keywords:
            if re.search(r'\b' + re.escape(kw), lower):
                return _CAT_MAP[cat_name]
    return Category.OTHER


def classify_with_confidence(text: str) -> list[tuple[Category, float]]:
    """Return all matching categories with a simple confidence score."""
    lower = text.lower()
    scores: dict[Category, int] = {}
    for cat_name, keywords in KEYWORDS.items():
        hits = sum(1 for kw in keywords if re.search(kw, lower))
        if hits > 0:
            scores[_CAT_MAP[cat_name]] = hits

    total = sum(scores.values()) or 1
    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    return [(cat, hits / total) for cat, hits in ranked]
