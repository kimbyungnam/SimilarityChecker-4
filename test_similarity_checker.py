from similarity_checker import SimilarityChecker


def test_length_score():
    checker = SimilarityChecker()

    assert checker.get_length_score("ASD,DSA") == 60

def test_length_score_different_length():
    checker = SimilarityChecker()

    assert checker.get_length_score("A,BB") == 0
