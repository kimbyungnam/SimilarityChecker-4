import pytest

from similarity_checker import SimilarityChecker


@pytest.fixture()
def checker() -> SimilarityChecker:
    return SimilarityChecker()


def test_alpha_score_all_same_alphabet(checker):
    assert checker.get_alpha_score("ASD,DSA") == 40


def test_alpha_score_all_different_alphabet(checker):
    assert checker.get_alpha_score("A,BB") == 0


@pytest.mark.parametrize(
    "text,score", [
        ("AA,AAE", 20),
        ("AB,BCD", 10),
    ]
)
def test_alpha_score_partially_same_alphabet(checker, text, score):
    assert checker.get_alpha_score(text) == score