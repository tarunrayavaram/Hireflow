"""Fast, credential-free checks for the transparent filtering layer."""
import unittest

from core.filters import apply_filters


class FilterTests(unittest.TestCase):
    def setUp(self) -> None:
        self.candidates = [
            {"name": "Alex", "skills": ["Excel", "GAAP"], "location": "San Francisco, CA", "experience": 5},
            {"name": "Sam", "skills": ["Excel"], "location": "Remote", "experience": 2},
        ]

    def test_strict_skills_and_experience(self) -> None:
        result = apply_filters(self.candidates, ["excel", "gaap"], min_experience=3)
        self.assertEqual([candidate["name"] for candidate in result], ["Alex"])


if __name__ == "__main__":
    unittest.main()
