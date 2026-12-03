"""Tests for the frozen Stage 3d prompt generator."""

import io
import json
import unittest
from contextlib import ExitStack, redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import make_prompts


ROUND_DIR = Path(__file__).resolve().parent
PROMPT_FILES = ("prompt-claude.md", "prompt-gemini.md")


class MakePromptsTests(unittest.TestCase):
    def setUp(self):
        stack = ExitStack()
        self.addCleanup(stack.close)
        self.output_dir = Path(stack.enter_context(TemporaryDirectory()))
        stack.enter_context(patch.object(make_prompts, "ROUND_DIR", self.output_dir))
        stack.enter_context(redirect_stdout(io.StringIO()))

    def test_reproduces_both_archived_rater_prompts(self):
        make_prompts.main()

        self.assertCountEqual(
            (path.name for path in self.output_dir.iterdir()), PROMPT_FILES
        )
        for name in PROMPT_FILES:
            with self.subTest(prompt=name):
                self.assertMultiLineEqual(
                    (self.output_dir / name).read_text(encoding="utf-8"),
                    (ROUND_DIR / name).read_text(encoding="utf-8"),
                )

    def test_preserves_quoted_item_text_without_revealing_answer_column(self):
        items = self.output_dir / "items.csv"
        items.write_text(
            'id,text,answer\n'
            'p01,"A learner said ""prêt"", then moved on.",private-01\n'
            'p02,Count the blocks.,private-02\n',
            encoding="utf-8",
        )

        with patch.object(make_prompts, "ITEMS_CSV", items):
            make_prompts.main()

        for name in PROMPT_FILES:
            with self.subTest(prompt=name):
                prompt = (self.output_dir / name).read_text(encoding="utf-8")
                _, _, item_section = prompt.partition("\n## Items\n\n")
                self.assertCountEqual(
                    item_section.splitlines(),
                    [
                        '- `p01`: A learner said "prêt", then moved on.',
                        "- `p02`: Count the blocks.",
                    ],
                )
                self.assertNotIn("private-01", prompt)
                self.assertNotIn("private-02", prompt)

    def test_missing_definition_fails_before_writing_either_prompt(self):
        snapshot = self.output_dir / "definitions.json"
        definitions = json.loads(
            (ROUND_DIR / "definitions-snapshot.json").read_text(encoding="utf-8")
        )
        del definitions["pacing-gate"]
        snapshot.write_text(json.dumps(definitions), encoding="utf-8")

        with patch.object(make_prompts, "SNAPSHOT", snapshot):
            with self.assertRaisesRegex(KeyError, "pacing-gate"):
                make_prompts.main()

        for name in PROMPT_FILES:
            self.assertFalse((self.output_dir / name).exists(), name)
