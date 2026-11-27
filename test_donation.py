from donation import check_eligibility

def test_eligible():
    assert check_eligibility(25,55)=="eligible"
def test_underage():
    assert check_eligibility(17,55)=="not eligible"
def test_low_weight():
    assert check_eligibility(25,45) == "not eligible"
def test_adove_age():
    assert check_eligibility(66,55) == "not eligible"