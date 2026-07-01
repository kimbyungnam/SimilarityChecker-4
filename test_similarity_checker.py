from similarity_checker import SimilarityChecker


def test_length_score():
    checker = SimilarityChecker()

    assert checker.get_length_score("ASD,DSA") == 60
