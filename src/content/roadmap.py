"""Beginner guitar roadmap. Order follows how most beginner courses (e.g.
JustinGuitar's Grade 1-3) sequence things: tuning/basics, then open chords
and strumming, then note-reading on the fretboard, then basic theory.
"""

ROADMAP = [
    {
        "id": "tuning",
        "title": "1. Gitarre stimmen",
        "tab": "Tuner",
        "description": (
            "Bevor irgendwas gut klingt, muss die Gitarre gestimmt sein. "
            "Geh in den Tuner-Tab und stimm alle 6 Saiten auf E A D G B e."
        ),
    },
    {
        "id": "first_chords",
        "title": "2. Erste offene Akkorde",
        "tab": "Theorie",
        "description": (
            "Lern die Griffe für Em, E, Am, A, C, D und G im Theorie-Tab. "
            "Nicht alle auf einmal - fang mit Em und Am an, die brauchen am "
            "wenigsten Finger."
        ),
    },
    {
        "id": "chord_changes",
        "title": "3. Akkordwechsel üben",
        "tab": "Akkord üben",
        "description": (
            "Wechsle langsam zwischen zwei Akkorden hin und her (z.B. Em -> Am), "
            "bis die Finger automatisch wissen wo sie hinmüssen. Nutze den "
            "Akkord-üben-Tab, um zu prüfen ob der Akkord sauber klingt."
        ),
    },
    {
        "id": "strumming",
        "title": "4. Strumming-Patterns",
        "tab": None,
        "description": (
            "Einfache Rhythmen schlagen (z.B. runter-runter-hoch-hoch-runter), "
            "erst ohne, dann mit Akkordwechseln dazwischen."
        ),
    },
    {
        "id": "fretboard_notes",
        "title": "5. Noten auf dem Griffbrett",
        "tab": "Noten",
        "description": (
            "Lern, welche Note auf welcher Saite/Bund liegt (Noten-Tab). Das "
            "Tonalphabet ist A-B-C-D-E-F-G, danach wieder A. Zwischen den "
            "meisten Nachbartönen liegt ein Halbton (ein Bund), zwischen E-F "
            "und B-C nur ein Halbton statt zwei (kein Kreuz/Bund dazwischen)."
        ),
    },
    {
        "id": "theory_basics",
        "title": "6. Musiktheorie-Grundlagen",
        "tab": None,
        "description": (
            "Dur-Tonleiter-Aufbau: Ganz-Ganz-Halb-Ganz-Ganz-Ganz-Halb (am "
            "Beispiel C-Dur: C D E F G A B C). Erklärt, warum manche "
            "Akkorde '-Dur' und manche '-Moll' heissen."
        ),
    },
    {
        "id": "advanced",
        "title": "7. Danach: Barée-Akkorde, Fingerpicking, Pentatonik",
        "tab": None,
        "description": (
            "Sobald die offenen Akkorde sitzen: Barée-Akkorde (greifbar überall "
            "auf dem Hals), Fingerpicking-Muster und die Moll-Pentatonik-Skala "
            "fürs Soloes spielen."
        ),
    },
]
