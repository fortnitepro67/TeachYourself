"""Which note letter sits at a given string/fret, for note-reading practice."""
from src.content.chords import STRING_NAMES  # ["E","A","D","G","B","e"], low E to high e

NOTE_NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]

# Open-string note name per string, matching STRING_NAMES order.
_OPEN_NOTE_INDEX = [NOTE_NAMES.index(name.upper()) for name in STRING_NAMES]

FRETS_SHOWN = 5


def note_at(string_index: int, fret: int) -> str:
    """Note letter name at this string (0=low E .. 5=high e) and fret (0=open)."""
    return NOTE_NAMES[(_OPEN_NOTE_INDEX[string_index] + fret) % 12]
