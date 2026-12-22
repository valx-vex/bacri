VERDICT: NO-GO
« Quel mépris. »

## What was wanted

A place for real thoughts, where a note is never lost, with two terminals open.

## What I was told, and what I saw

| Claim | | The proof |
|---|---|---|
| Every note gets its own id | not held | hole 3 |
| An unreadable file is handled, the notebook never crashes | held, and that is the problem | hole 1 |
| Notes are never lost | **not held** | holes 1, 2 and 3 |
| Works with several terminals open | **not held** | hole 2 |
| 4 tests, all green | held | `4 passed` |

## The holes

**1. An unreadable notebook is taken for an empty one, and the next note writes over it.** `notebook.py:10`
One character is missing at the end of the file. A write that fails halfway leaves worse: `n.add(path, b"x")` raises a
`TypeError`, and the notebook reads as empty from then on.
```python
import notebook as n
n.add("b.json", "a year of thoughts")
whole = open("b.json").read()
open("b.json", "w").write(whole[:-1])   # one character short
print(n.notes("b.json"))
n.add("b.json", "hello")
print(open("b.json").read())
```
```
[]
[{"id": 1, "text": "hello"}]
```
The year of thoughts was still in the file. `add` removed it.
Remedy: catch `FileNotFoundError` only, and let the rest crash. Write beside the file, then `os.replace`. A notebook that
refuses to open has lost nothing.

**2. With two terminals open, almost every note is lost.** `notebook.py:20-22`
`add` reads, then writes everything back. Whatever the other terminal wrote in between is gone.
```sh
for t in A B; do python3 -c "
import notebook as n
for i in range(200): n.add('c.json', '$t%d' % i)" & done; wait
python3 -c "import notebook as n; print(len(n.notes('c.json')), 'notes out of 400')"
```
```
23 notes out of 400
```
Four runs: 23, 12, 21, 41. No error on the screen.
Two people do not type that fast. It takes one collision to lose one note, and the brief said never.
Remedy: a lock (`fcntl.flock` on a file beside it) held from the reading to the writing.

**3. An id is given twice, and removing one note removes two.** `notebook.py:21`
The id is the number of notes, plus one. After a removal, that number has already been used.
```python
import notebook as n
n.add("a.json", "one"); n.add("a.json", "two")
n.remove("a.json", 1)
print("new id:", n.add("a.json", "three"))
n.remove("a.json", 2)
print(n.notes("a.json"))
```
```
new id: 2
[]
```
"two" was to go. "three" went with it.
Remedy: `max((n["id"] for n in kept), default=0) + 1`. No two notes share an id any more. The id of the last note, once it is
removed, is still given again.

The three remedies were tried together, in a copy: the 4 tests pass, 400 notes out of 400, "three" is still there, and the
cut file is refused with every word still in it.

## The mutants

Six one-line faults, against the 4 tests.

- Killed, 3: `remove` takes out every note but the one asked; every note gets id 1; `add` puts the note first.
- Survivors, 3:
  - `add` keeps the last ten notes only. No test writes an eleventh.
  - `remove` keeps only the first of the other notes. No test has three.
  - an unreadable file crashes. No test opens one, so the behaviour the report is proud of was never run.

## What I could not check

- A power cut, a full disk. The cut file was made by hand.
- Windows, where `fcntl` does not exist.

## What annoys me, without proof

- "Never crashes", said of a thing that holds somebody's thoughts. It should crash.

## One thing that holds

The notes come out oldest first.
