# Findings

One day, one app. Echo Album keeps old conversations with AIs, and lets you write notes between them. The question was: can
it still lose a sentence you wrote? The answer was yes, several times. The losses told here were fixed the same day and
replayed on invented notes.

**1. The words typed during "Saving…"**
You save. The album is busy, the screen says "Saving…", you go on typing, the page closes. The first sentence is there. The
second is nowhere: the draft was declared done as a whole, when only its first words had been sent. Five ways led to it, and
in two of them the screen was saying "These words are kept while you write."

**2. Seven seconds**
You make a new Space, write a note in it, save it, and press ⌘Z. "Undo" was still about the making of the Space, for seven
seconds. The Space went, with the saved note. The screen said "Undone." It was exact.

**3. The short copy that took the long one with it**
The album had half a sentence, the browser had all of it. On a slow start, the page showed the half. You clicked "Keep
writing", or "Let it go", and the whole one was erased with it. It takes two pieces of bad luck, and I had to fake the slow
start to see it. I said it was rare. It was fixed anyway.

**4. Saved, said the page**
Two windows on the same note. One takes the note out, the other writes ten lines in it and saves. The server answered 200,
the page showed the ten lines. They were stored in a block that no longer appeared anywhere, and that is thrown away after a
day.

**5. The file name that ate the document**
Somebody writes a file name on one line, between two sets of three backticks. The export took it for an open block of code,
and politely added a closing one at the end. That one opened a block. The rest of the document went in: voices, dates, notes.

**6. The monkey that saw nothing**
This one is mine. I wrote random gestures in two tabs, where no typed word may be missing at the end. Eight games, 220 words,
none lost. Then I ran it on a version I knew was broken: three games, nothing seen either. It proved nothing. I wrote a
narrower probe, which found 6 losses in 20 on the broken version, and 0 in 19 on the repaired one. That one counts.
