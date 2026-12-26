<!-- LTeX: language=en-GB -->

# How this course is made

*[Version française](comment-cest-fait.md)*

This text is for the **reader** of a course, whether a student or simply curious.
It explains how the course is written, proofread and updated. The documents it
cites are public: anyone can go and see the details. They are **in French**.

## Written, open and versioned rules

The course is not written as inspiration comes: it follows explicit rules,
published in this repository, and a typesetting template, published next to it.

- **The conventions** (this repository) say what text goes around the statements,
  in what order, with what notations. The common core is in
  [`communes.md`](communes.md), then there is one file per medium:
  [`poly.md`](poly.md) for the lecture notes, [`slides.md`](slides.md) for the
  slides, [`td.md`](td.md) for the tutorials, [`exam.md`](exam.md) for the exams.
- **The template** ([`ocots/latex-template`](https://github.com/ocots/latex-template))
  says how all this is typeset: commands, environments, rendering.

The main thread of the conventions, in one sentence: avoid statements that follow
one another without text around them. Each theorem is introduced by a sentence that
says why it comes, and followed by a sentence that uses what it brings.

Each course **pins a version** of these rules: its own page "How this course is
made" says which one, and that version is the reference for the course, not
necessarily the latest.

## An explicit proofreading method

The course is proofread in passes, following a method written in
[`methode.md`](methode.md). In short:

- a pass is **either about form or about substance**, never both at once: a
  pass about form leaves the mathematical substance alone; a change of substance is
  submitted to the author, sometimes after it has gone in;
- the work moves forward in small, coherent **batches**, each one checked, and
  proofread by the agent, before it is recorded;
- a few rules are **checked by the tool that builds the course**; the others,
  often the most important, are checked by eye: the tool certifies nothing;
- each pass leaves a **trace**: what had been decided, what has changed, what
  remains to be checked.

## Writing assisted by an agent

The writing and the proofreading are done **with the assistance of a
conversational agent**. The agent proposes; the author decides what goes in. The
author does not, however, read every change in detail: an error can slip through,
and reporting it is a good way to contribute.

Each change goes through a *pull request*, which says what changed, why, and what
was checked. It is in the working repository of the course, which is not public;
the changelog of the course is.

The rules the agents follow are published in
[`ocots/agent-rules`](https://github.com/ocots/agent-rules).

## Several ways to check, none of them perfect

Nothing guarantees that a course is free of errors. Several means increase the
confidence one can have in it, each in its own way:

- the **written proofs**, which you can read and redo;
- for some of the statements, a proof in **Lean**, checked by computer;
- **models**, which satisfy the hypotheses of a statement, and
  **counter-models**, which show that one of them cannot be dropped;
- **computations and figures** that you can run again.

Lean checks the proof of the *formal* statement; it does not know whether that
statement says the same thing as the sentence of the course. The author does not
systematically proofread this correspondence: comparing the two is a good way to
contribute.

## An open course that evolves

The course is not frozen: it is corrected and completed from one version to the
next, and its changelog says what has changed. The idea is to be as transparent
as possible, so that anyone can read, redo and reproduce.

**An error, an omission, a result you cannot reproduce?** Open an *issue* in the
public repository of the course; its address is on the site and in the PDF. If
possible, give the page and the section. Even a doubt or a question is useful,
and you do not need to suggest a correction.
