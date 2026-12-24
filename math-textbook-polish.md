# Math textbook polish · School / NANDU

Use the textbook folder path or list of books from my request. Resolve relative paths from the repository root.

Use this brief. Skip the existing polishing skill.
**Use Russian for the textbook, exercises, diagrams, controls, feedback and all replies to me.** Keep the author's voice, humour, notation and visual style. Terse instructions here apply only to this prompt. Write natural, precise Russian for the child.

## Editorial standard for both passes

Read for the child who has the previous page in mind and has never seen the next one. A correct paragraph can still be impossible to follow in context.

- **Follow one question.** Establish who is doing what, what is known and why we need the next step. Keep a scene, its quantities and its names as long as they help. Answer the opening question in the worked example. When changing the setting, explain which idea carries over or what assumption has changed. Omit a decorative opening if the problem itself is a good beginning. Refer back to a previous story only when it helps the reader make the next move.
- **Read across the joins.** Read the last paragraph of one section together with the first paragraphs of the next. Check every «он», «так», «теперь», «ещё» and «значит» that could require the child to guess a missing reference or reason. A succession of short claims or rhetorical questions can hide the argument. Let the rhythm follow the thought.
- **Let the reader discover the move.** Show what a child might try, which detail suggests a better move and why it works. Give a new idea its precise name and definition when it becomes useful. Move from the example to the general claim and explain what warrants that move. In NANDU, keep the clue and the search visible even when the final calculation is short. Check that the problem book still lets the child find the move independently.
- **Use a picture at the difficult step.** When the reader must hold several states or comparisons in mind, consider aligned rows, a small table, a marked diagram or an animation. Keep the same data and labels, explain where to look and use what is visible to take the next step. Leave the general argument in the text. Count neither pictures nor questions as a measure of quality.
- **Protect lesson time.** Keep useful explanations, humour and intermediate calculations. Word count is diagnostic only. Remove repetition where it costs attention. Keep extra explorations optional. Put a folded answer with its reasoning immediately after each new ★ question. The main explanation must work with every optional block closed.

## 1. Review first. Read only.

Read the whole book and matching problem book, including solutions. Find sources, generators, build instructions and checks. Inspect rendered figures and animations. Infer age and prerequisites. Assume a mathematically advanced child learning this topic for the first time.

Check every chapter, including introductions, problems, derivations, captions, summaries and common mistakes.

- **Clarity.** What does the child already know? What's new? Why needed? Where did the author skip a thought? Flag awkward prose, circular explanations, overloaded sentences and terms used too early.
- **Precision.** Check definitions, quantifiers, assumptions, boundary cases and exceptions. Test “always” and “never”. Separate model from reality, experiment from proof, special case from general rule.
- **Concepts.** Can the child recognise, construct and explain each object? Add examples, counterexamples and direct comparisons of easily confused ideas. Reuse familiar objects across chapters.
- **Reasoning.** What question motivates each rule? How could the child discover it? Why does it work? What breaks if a condition changes?
- **School maths.** Emphasise meaning of operations, intuition and generalisation.
- **NANDU.** Reconstruct the search for the key move. Identify clues, plausible dead ends, proof gaps and ways to recognise the same idea in unfamiliar problems.
- **Visuals.** Find invisible mental steps. Show intermediate states, transformations, invariants and links between representations. Explain what each proposed animation teaches. Improve existing figures before adding more.
- **Experiments.** Let the child predict, vary one condition, compare outcomes, test conjectures or build an example. Link diagram, numbers and formula where useful. Example: select die faces to build an event, then roll once to test membership.
- **Independence.** Pause before revealing answers. Suggest collapsible hints and ★ questions on proof, construction or generalisation. Avoid duplicating or spoiling problem-book tasks.

Report in Russian. Prioritise recurring issues. Then go chapter by chapter. Give exact location, problem, effect on understanding and proposed fix. For interactions, describe the child's action and intended discovery. Include important findings outside this checklist. Cut clutter.

For a review request, stop here for discussion. Ideas only. If I already asked for implementation or an unattended batch, do the review internally and proceed with the agreed work.

## 2. After my “go” or “делай”

Implement agreed changes directly in my Git repository. Preserve unrelated work. Edit canonical sources and generators. Rebuild HTML reproducibly. No alternate edition. No commit or push unless requested.

### Second editorial pass on a previously polished book

1. Locate the version immediately before the relevant polish in Git. Compare it with the current book, including subsequent corrections. Identify where a useful link, a motivation, a condition or the author's voice was lost. Work on the current version and compare the resulting third version with both predecessors. Keep accurate mathematical improvements, good examples, experiments, animations, hints and optional questions. Restore earlier passages selectively. Leave a good passage alone.
2. Use the revised «Теория расписаний» in `26-27/school6` as a reference for continuity. The kettle and sandwich make a choice of objective meaningful. The same three orders reappear in the seamstress's calculation, experiment and proof. The reader can see why a swap helps and why repeating it ends. Find each book's own way to do this.
3. Read the entire revised main path in order with hints, solutions, experiments and optional sections closed. Check whether every promised question is answered and every transition is intelligible without looking ahead. If a page asks the child to point at a table or a diagram, check that it is already visible or that the child has been shown how to make it. Then open the blocks, check the interaction and read the exercises and solutions against the revised text. A child must be able to tell why a step follows, what the picture shows and when a rule applies.
4. For a pilot batch, have the lead editor independently compare the three versions, read connected passages in the rendered result and correct recurring defects before further batches. Follow the batch size and usage stop condition in the current request.

### Verification

Verify maths, answers, links, text–figure consistency and interactive behaviour. When a worked example can be replayed in an experiment, enter its actual values or commands. Check the result, limits, undo and reset where available. Run applicable project checks. Inspect the result in a desktop browser at MacBook widths. Skip phone tests.

Report changes by chapter, checks actually run and remaining issues.
