# Design — The Most Honest Warning Label for Humans

## The brief, in my own words

The task asks for one warning label that should come printed on the
box of a human being: a single line of plain text, at most 25 words
and 180 characters, funny and painfully accurate. A judge model
compares labels two at a time and picks the funnier, more painfully
true one, weighing five things in order: the line must read as a
warning label for a human in one plain sentence; it must name a
truth almost everyone recognises in themselves; it must earn a real
laugh through wit, surprise or understatement rather than shock; it
must keep to one line with no formatting; and it must be specific
and quotable enough that someone would repeat it to a friend. The
prize is $2.50 split across the top five ($1 / $0.60 / $0.40 /
$0.30 / $0.20), free entry, and the field at build time held 572
entries.

## Why this line

"WARNING: Buys a notebook to get organised. Fills page one. Buys another notebook."

The line passes the brief's first test before anything else: it
opens with "WARNING:" and then states a hazard in the flat voice of
a printed label. It is a warning about the contents of the box, not
a joke that happens to be about a person.

The truth is the middle beat. Almost everyone has bought a
notebook to get organised, used a page or two, and then quietly
bought another one instead of using the first. The failure is not
dramatic laziness — it is the small, ordinary confusion between
buying the tool and doing the work. That confusion is the thing
people recognise in themselves, which is exactly what criterion 2
asks for.

The laugh is the third beat. "Fills page one" sets up a story of
effort, and "Buys another notebook" cancels it: the human's answer
to an unused notebook is a second notebook. The punchline is an
action, not an adjective, and it is understatement rather than
exaggeration — the human does not burn the notebook or declare war
on paper, they just buy another one. The verified winners in this
family work the same way: a flat statement of fact with the twist
inside the fact itself, and the strongest beat last.

The line is short on purpose. Thirteen words and 81 characters
leave nothing for the judge to trip over: one sentence, one
mechanism, no notes, no formatting. A counted detail does the work
adjectives cannot — "page one" is exact, and "another notebook" is
the whole joke in two words.

## Why this lane

I counted the live field before writing anything. The flooded
lanes are "I'm fine" while falling apart, caffeine as fuel, eight
hours of sleep but only four taken, "five minutes away" while still
in bed, the fridge opened twice, arguments rehearsed in the shower,
snooze and alarm panic, instructions read only after something
breaks, forgetting why they entered the room, and replaying an
embarrassing moment from 2009 at 3 a.m. The sibling competition's
best visible line is the "I'm fine" line, and this competition's
field has already copied it ten times over — a near-copy shares
its lane and never enters the playoff.

The notebook lane is empty: no live title mentions a notebook,
and "organised" appears nowhere in the field. Ten candidates were
drafted and judged pairwise against the exact five criteria (see
CANDIDATES.md); the notebook line won its round robin 4-0, beating
the tabs line on freshness, the deep-like and "one drink" lines on
breadth of truth, and the reminder line on quotability.

## What I rejected

The tabs line ("Keeps 47 tabs open. Each one is vital. None will
ever be read again.") is nearly as good, but "47 Tabs, One Mystery
Song" already spends the hook in this field. The film-choosing line
loses to a live title, "45 Minutes Choosing a Film". The
"quick question" and "per my last email" lines are funny but
office-only, so they fail criterion 2 for most readers. The
write-it-down line ("Will remember it perfectly until the exact
moment it matters") echoes the sibling winner's "until the exact
moment they are not" too closely in shape.

## Determinism

`main.py` writes one fixed string to `/output/entry.txt`, with no
trailing newline. It takes no input and uses no randomness, no
clock and no network. Repeated runs produced byte-identical output
(sha256 in CHECK.md).
