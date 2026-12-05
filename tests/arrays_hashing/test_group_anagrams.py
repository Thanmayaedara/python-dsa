from arrays_hashing.group_anagrams import group_anagrams


def normalize(groups):
    # groups and the words inside them can come back in any order
    return sorted(sorted(group) for group in groups)


def test_example():
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert normalize(result) == normalize([["eat", "tea", "ate"], ["tan", "nat"], ["bat"]])


def test_empty_word():
    assert normalize(group_anagrams([""])) == [[""]]


def test_single_word():
    assert normalize(group_anagrams(["a"])) == [["a"]]


def test_duplicates_stay_in_one_group():
    assert normalize(group_anagrams(["ab", "ba", "ab"])) == [["ab", "ab", "ba"]]


def test_same_letters_different_counts_are_not_anagrams():
    # "aab" and "abb" share letters but not counts
    assert normalize(group_anagrams(["aab", "abb", "bab"])) == [["aab"], ["abb", "bab"]]


def test_no_anagrams():
    assert normalize(group_anagrams(["abc", "def", "ghi"])) == [["abc"], ["def"], ["ghi"]]
