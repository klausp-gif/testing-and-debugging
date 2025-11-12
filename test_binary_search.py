import pytest, binary_search

@pytest.mark.parametrize('list_in, target, expected', [
    ([5, 6, 1], 5, True),
    (list(range(1, 1001)), 500, True),
    ([], 1, False),
    ([0], 0, True),
    ([1, 2, 3], 4, False),
    ([1, 2, 1, 2], 2, True),
    ([0, -10, 100], -10, False)])

def test_binary_search(list_in, target, expected):
    assert binary_search.binary_search(list_in, target) == expected