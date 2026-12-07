import sys
sys.path.append(".")

from src.content.fretboard import note_at


def test_open_strings_match_standard_tuning():
    assert note_at(0, 0) == "E"  # low E
    assert note_at(1, 0) == "A"
    assert note_at(2, 0) == "D"
    assert note_at(3, 0) == "G"
    assert note_at(4, 0) == "B"
    assert note_at(5, 0) == "E"  # high e


def test_fifth_fret_low_e_is_a_common_tuning_reference():
    # 5th fret low E == open A string, the classic "tune by ear" reference
    assert note_at(0, 5) == note_at(1, 0)


def test_twelfth_fret_is_the_octave_of_the_open_string():
    for string in range(6):
        assert note_at(string, 12) == note_at(string, 0)


if __name__ == "__main__":
    test_open_strings_match_standard_tuning()
    test_fifth_fret_low_e_is_a_common_tuning_reference()
    test_twelfth_fret_is_the_octave_of_the_open_string()
    print("ok")
