def test_check_for_item_in_list():
    assert 1 in [2, 3, 4]

def test_chck_item_string_in_list():
    assert "a" in ["a", "b", "c"]

def test_check_string_in_string():
    assert "busy" not in "buzzword"