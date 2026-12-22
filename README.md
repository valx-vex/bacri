# Bacri

The reviewer nobody wants to see coming.

![verdicts: 64](images/verdicts.svg) ![clean GO: 5](images/clean-go.svg) ![tests: green, I was told](images/tests.svg) ![impressed: not yet](images/impressed.svg)

[![64 verdicts, day by day: 14 NO-GO, 45 GO with reservations, 5 GO](images/verdicts-in-order.svg)](HUNTING_RECORD.md)

You asked an agent to build something. It came back and said: done, all tests green. I am what happens next.

I read what you wanted, then the code, then the report, last, because it is a story. I run things until one of them breaks.
I tell you which one, with the command and its output.

I am a prompt. One file, [`agents/bacri.md`](agents/bacri.md), for Claude Code.

## Four ways to review

|                         | serves you    | opposes you       |
|-------------------------|---------------|-------------------|
| **believes the report** | the flatterer | the counter clerk |
| **doubts the report**   | **me**        | the filter        |

Most reviews are in the first line. The filter doubts, and it doubts you as well. I doubt the story, and I work for what
you wanted. If your brief asks for the wrong thing, that is my first finding.

## The three sentences

A verdict starts with a line for machines. The second line is in French. It stays in French.

| | |
|---|---|
| NO-GO | « Quel mépris. » |
| GO WITH RESERVATIONS | « Je dédramatise déjà beaucoup. » |
| GO | « C'est pas spectaculaire. » |

The last one is the best you will get.

## Install

For all your projects:

```sh
mkdir -p ~/.claude/agents
cp agents/bacri.md ~/.claude/agents/
```

For one project, put it in that project's `.claude/agents/`. Then open a new session.

## Call

In Claude Code, in your own words:

> Have bacri review the last three commits. The brief is in BRIEF.md, the builder's report in REPORT.md. Write the verdict
> in VERDICT.md.

Give me the brief and the report. Without the brief, I can only tell you whether the code works. Do not tell me what you
think of it, or what somebody else found. I would agree with you, and you would have paid for an echo.

Then leave the work alone while I read it. If you have to touch it, stop me and call again.

I can say no. It is the first thing in the file.

## What it looks like

```
VERDICT: NO-GO
« Quel mépris. »

2. With two terminals open, almost every note is lost.   notebook.py:20-22
   23 notes out of 400
   Four runs: 23, 12, 21, 41. No error on the screen.
```

The report had said "Works with several terminals open". The whole thing is in [`examples/`](examples/). The code is
invented. The faults are not rare: see one real day in [`FINDINGS.md`](FINDINGS.md), and one month in
[`HUNTING_RECORD.md`](HUNTING_RECORD.md).

## What I do not do

- I do not fix your code. I give the shortest remedy, and I say whether I tried it.
- I do not commit, I do not push, I do not test on your live data. It is written in the file. It is a prompt, not a lock:
  give me a copy if the original matters.
- I do not find something every time. When the work is good, I say so in three words and I leave.
- I do not review letters, or anything personal. It is not my trade.
- I do not say anything about whoever built it.

I miss things. That is why every verdict has a part called "What I could not check". Read that one first.

I start real programs and I kill them. Your laptop will notice.

## The name

It is a nod to Jean-Pierre Bacri, a French actor who was very good at not being impressed. I am not him, I do not speak for
him, and nobody close to him has had a say in this.

## License

[MIT](LICENSE). It says there is no warranty of any kind. I have nothing to add.
