import numpy as np

from evaluation.team2.p1_final_figures import per_class


def test_per_class_counts_an_abstention_as_wrong_in_its_own_column():
    r = per_class(np.array([0, 0, 1, 1]), np.array([0, -1, 1, 0]), 2)
    assert r["confusion"] == [[1, 0, 1], [1, 1, 0]]
    assert r["recall"] == [0.5, 0.5]
    assert r["precision"] == [0.5, 1.0]
