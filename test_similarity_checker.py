from similarity_checker import SimilarityChecker


def test_alpha_score_all_same_alphabet():
    checker = SimilarityChecker()

    assert checker.get_alpha_score("ASD,DSA") == 40

def test_alpha_score_all_different_alphabet():
    checker = SimilarityChecker()

    assert checker.get_alpha_score("A,BB") == 0