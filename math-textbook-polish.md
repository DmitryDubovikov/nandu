# Math textbook polish · School / NANDU

Use this brief to review or revise existing material. **First read and apply [the shared pedagogical principles](math-textbook-principles.md).** For a new topic, start with [the writing brief](math-textbook-writing.md). If you are reviewing a draft under that brief, continue here.

Use the textbook folder path or list of books from my request. Resolve relative paths from the repository root. Skip the existing polishing skill. Keep the textbook, exercises, diagrams, controls, feedback and replies in Russian.

## 1. Review before editing

For a book, read the whole textbook and matching problem book, including solutions. For a single chapter, read it with the neighbouring transitions and the relevant exercises and solutions. Find sources, generators, build instructions and checks. Inspect rendered figures and animations. Infer age and prerequisites.

Use the shared principles to diagnose concrete problems. Check every chapter, including introductions, derivations, captions, summaries and common mistakes.

1. **Read in order with optional blocks closed.** Track the opening question through the worked example to its answer. Mark each place where a child would have to guess who is acting, what changed or why a step follows. Read across section and page boundaries.
2. **Reconstruct the search.** Solve each problem from its statement. Identify the clue that would suggest the move to a first-time reader. Check definitions, assumptions, calculations, proof of the general case and exceptions. Test a tempting wrong answer against the explanation of the mistake.
3. **Open the optional blocks.** Check what the child can attempt before each hint, what the hint reveals and whether the next paragraph assumes it was opened. Check every ★ question against its folded answer. Compare the worked examples with the independent tasks for accidental spoilers.
4. **Follow the instructions on the page.** Check that each referenced row or diagram is already visible or that the child knows how to construct it. Try the requested actions. Locate any step where the child must remember several states at once. Improve existing figures first. For each proposed visual or experiment, identify the action or observation that helps the child take the next step.
5. **Judge lesson time by what the child must do.** Account for reading, calculation, drawing and independent attempts. Distinguish required work from optional exploration. Keep passages that already work.

Report in Russian. Prioritise recurring issues. Then go chapter by chapter. Give exact location, problem, effect on understanding and proposed fix. For interactions, describe the child's action and intended discovery. Include important findings outside this checklist. Cut clutter.

For a review request, stop here for discussion. Ideas only. If I already asked for implementation, a new draft or an unattended batch, do the review internally and proceed with the agreed work.

## 2. Implement when requested

Implement agreed changes directly in my Git repository. Preserve unrelated work. Edit canonical sources and generators. Rebuild HTML reproducibly. No alternate edition. No commit or push unless requested.

### Second editorial pass on a previously polished book

1. Locate the version immediately before the relevant polish in Git. Compare it with the current book, including subsequent corrections. Identify where a useful link, a motivation, a condition or the author's voice was lost. Work on the current version and compare the resulting third version with both predecessors. Keep accurate mathematical improvements, good examples, experiments, animations, hints and optional questions. Restore earlier passages selectively. Leave a good passage alone.
2. Use the revised [«Теория расписаний»](26-27/school6/math6_8_raspisaniya_uchebnik.md) as a reference for continuity. The same three orders reappear in the seamstress's calculation, experiment and proof. The reader can see why a swap helps and why repeating it ends. Find each book's own way to do this.
3. For a pilot batch, have the lead editor independently compare the three versions, read connected passages in the rendered result and correct recurring defects before further batches. Follow the batch size and usage stop condition in the current request.

### Verification

Read the revised main text in order in the rendered edition with all optional blocks closed. Then expand the blocks and check their contents and placement. Read the exercises and solutions against the revised text. Confirm that the final version addresses each issue without losing a necessary explanation.

Verify maths, answers, links, text–figure consistency and interactive behaviour. When a worked example can be replayed in an experiment, enter its actual values or commands. Check the result, limits, undo and reset where available. Run applicable project checks. Inspect the result in a desktop browser at MacBook widths. Skip phone tests.

Report changes by chapter, checks actually run and remaining issues.
