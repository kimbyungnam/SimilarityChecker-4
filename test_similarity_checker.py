import pytest

from similarity_checker import SimilarityChecker


@pytest.fixture()
def checker():
    return SimilarityChecker()


def test_length_score(checker):
    assert checker.get_length_score("ASD,DSA") == 60


@pytest.mark.parametrize(
    "text,score",
    [
        ("A,BB", 0),
        ("AA,AAE", 30),
        ("AAABB,BAA", 20),
    ]
)
def test_length_score_different_length(checker, text, score):
    assert checker.get_length_score(text) == score
