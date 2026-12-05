from arrays_hashing.twosum import get_target_two_sum_brute_force, get_target_two_sum_hash_map


def test_get_target_two_sum_brute_force ():
    assert get_target_two_sum_brute_force([2, 7, 11, 15], 9) == [0,1]
    assert get_target_two_sum_brute_force([3, 2, 4], 6) == [1,2]
    assert get_target_two_sum_brute_force([2, 7, 11, 15], 9) == [0,1]

def test_get_target_two_sum_hash_map ():
    assert get_target_two_sum_hash_map([2, 7, 11, 15], 9) == [0,1]
    assert get_target_two_sum_hash_map([3, 2, 4], 6) == [1,2]
    assert get_target_two_sum_hash_map([2, 7, 11, 15], 9) == [0,1]