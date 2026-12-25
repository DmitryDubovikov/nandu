# Math textbook writing · School / NANDU

Use this brief for a new topic, chapter, textbook or set of exercises. **First read and apply [the shared pedagogical principles](math-textbook-principles.md).** For revision alone, use [the polishing brief](math-textbook-polish.md).

Resolve paths from the repository root. Follow the scope of the request. If asked for a plan, return the plan. If asked to write, plan internally, write and review the result in the same task unless the user requests a checkpoint.

## 1. Find the starting point

Read the relevant course instructions, roadmap, neighbouring chapters and exercises where available. Identify the child's prerequisites, likely misconceptions, the available lesson time and what a successful independent attempt should look like. Check the local conventions for sources, notation, solutions, diagrams and builds.

- For school maths, locate the topic in the course. Identify the familiar operation, object or model the child can start from and the idea needed by the next topic.
- For NANDU, work from the relevant solved problems and model solutions. Identify the key move, the clue that makes it discoverable and the justification of completeness. Choose teaching examples that leave the target problems worth solving.

## 2. Plan the sequence of discoveries before drafting

Work backwards from a problem the child should eventually solve unaided. Then walk forwards in the order the child will encounter the ideas. For each substantial step, decide the following.

1. What can the child already do? Which concrete question can they attempt now?
2. What will they probably try? What result, obstacle or surprise calls for a new idea?
3. What can they see, draw, count or change to discover it? Where should we pause?
4. What needs a name, a definition or a proof? Which condition matters?
5. What can they now do on their own? How does that prepare the next question?

If a step needs knowledge introduced later, change the order or supply the missing experience. Keep these planning questions out of the published chapter.

### Example of a plan for one discovery

The child can count unit squares and measure a boundary. The goal is to decide whether rectangles of equal area must have equal perimeters.

| What happens in the lesson | What the child can discover |
| --- | --- |
| «Из 12 одинаковых квадратных плиток выложили на клетчатой бумаге прямоугольник 3 × 4 без просветов и наложений. На рамку ушло 14 палочек, каждая длиной со сторону плитки. Хватит ли этих палочек для любого прямоугольника из тех же 12 целых плиток?» | The tiles stay the same. The shape can change. There is a prediction to make. |
| Let the child rearrange the tiles into two rows and count the exposed edges. | The 2 × 6 frame needs 16 sticks. One counterexample settles the opening question. |
| Ask whether 16 sticks will always suffice. Leave time to look for another arrangement. | A 1 × 12 frame needs 26 sticks. To guarantee enough for every arrangement, we need to know why the list is complete. |
| Pair the whole-number factors of 12, counting rotations once. | The shorter side is at most 3 since 4 × 4 exceeds 12. Pairing each possible shorter side with its partner gives 1 × 12, 2 × 6 and 3 × 4. The largest perimeter is 26. |

The second question introduces a reason to prove completeness. Use it only if that is part of the lesson. The counterexample already achieves the first goal.

## 3. Write the chapter and its exercises

Draft a connected explanation in the course's voice. Try the problem before writing the solution. Decide which intermediate result the child should produce, what help to offer if stuck and what the text must explain afterwards. Follow the local solution format. Keep the reasoning that leads to the first useful expression visible.

For each diagram or experiment, specify the exact state the child sees, what they should try and how the outcome advances the argument. Use the worked example's actual data. Make the main explanation readable even when the child skips the interaction.

Choose independent exercises for the intended skills. Include a chance to recognise the idea in a changed setting. Solve each exercise from its wording alone, then check that hints, answers and solutions agree. Avoid introducing a new prerequisite in the exercise by accident.

## 4. Review the draft as a first-time reader

Read [the polishing brief](math-textbook-polish.md) and apply its review and verification steps to the new draft. Fix the issues you find as part of writing. The historical comparison applies only to previously polished material. For a new chapter, compare the result with the intended discoveries and the independent exercises.

When working in the repository, follow the local source and build conventions. Preserve unrelated work. Commit or push only if requested. Report in Russian what the child learns to do, what you actually checked and any remaining limitations.
