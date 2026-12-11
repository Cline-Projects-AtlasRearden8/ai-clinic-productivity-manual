"""Pytest tests for the AI Clinic Productivity Manual.

Verifies that:
- All documentation files exist
- Total word count across guides exceeds 3000 words
- No TODOs or placeholder content
- README has a Usage section with copy-paste commands
"""

import os
import re
import pytest


DOCS_DIR = "/workspace/agent-labs/cline-lab/ai-clinic-productivity-manual/docs"
README_PATH = "/workspace/agent-labs/cline-lab/ai-clinic-productivity-manual/README.md"


def _word_count(filepath):
    """Count words in a file, ignoring markdown syntax."""
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()
    # Remove markdown code blocks
    text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    # Remove inline code
    text = re.sub(r"`[^`]+`", " ", text)
    # Remove markdown links but keep the text
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    # Remove headers, bold, italics
    text = re.sub(r"#{1,6}\s*", "", text)
    text = re.sub(r"\*\*([^\*]+)\*\*", r"\1", text)
    text = re.sub(r"\*([^\*]+)\*", r"\1", text)
    # Remove URLs
    text = re.sub(r"http\S+", " ", text)
    # Remove parentheses content that's not at the start
    words = text.split()
    return len(words)


def _has_todos(filepath):
    """Check if file contains TODO or placeholder text."""
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()
    return bool(re.search(r"\b(TODO|FIXME|XXX|HACK|placeholder)\b", text, re.IGNORECASE))


def _has_usage_section():
    """Check if README has a Usage section with copy-paste commands."""
    with open(README_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    return bool(re.search(r"##?\s*Usage|Quick.?Start|Copy.paste", text, re.IGNORECASE))


def _file_exists(filepath):
    """Check if file exists."""
    return os.path.isfile(filepath)


# List of doc files that count toward the 3000+ word requirement
DOC_FILES = [
    "getting-started.md",
    "appointment-scheduling.md",
    "patient-communication.md",
    "documentation-framing.md",
    "inventory-tracking.md",
]


class TestDocsExist:
    """Test that all required documentation files exist."""

    @pytest.fixture(autouse=True)
    def setup(self):
        self.docs = {}
        for doc in DOC_FILES:
            path = os.path.join(DOCS_DIR, doc)
            self.docs[doc] = _file_exists(path)

    def test_all_doc_files_exist(self):
        """All documentation files should exist."""
        for doc, exists in self.docs.items():
            assert exists, f"Missing documentation file: {doc}"


class TestWordCount:
    """Test that total word count across guides exceeds 3000."""

    def test_total_word_count_exceeds_3000(self):
        """Total words across all doc files should exceed 3000."""
        total_words = 0
        for doc in DOC_FILES:
            path = os.path.join(DOCS_DIR, doc)
            if os.path.isfile(path):
                words = _word_count(path)
                total_words += words
        assert total_words > 3000, f"Total word count is {total_words}, expected > 3000"


class TestNoToDoPlaceholders:
    """Test that documentation files have no TODOs or placeholders."""

    def test_no_todo_placeholders(self):
        """No file should contain TODO, FIXME, XXX, HACK, or placeholder text."""
        for doc in DOC_FILES:
            path = os.path.join(DOCS_DIR, doc)
            if os.path.isfile(path):
                assert not _has_todos(path), f"Found TODO/placeholder in {doc}"


class TestReadmeUsageSection:
    """Test that README has a Usage section."""

    def test_readme_has_usage_section(self):
        """README should have a Usage section with copy-paste commands."""
        assert _has_usage_section(), "README missing Usage section with copy-paste commands"