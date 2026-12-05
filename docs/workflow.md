# Cumulative research workflow

## 1. Authenticate the starting point
Record the exact source version, assumptions, definitions and scope. Label conjectures, imported comparisons and verified results separately. Preserve original sources; never present an editorial reconstruction as the original.

## 2. Divide work by questions, not by desired answers
Assign narrowly scoped branches: derivation, independent counterexample search, numerical verification, and synthesis. Maintain distinct scientific projects as independent: a result in one does not become an assumption or evidence in another merely because it is suggestive. Record shared model, training, source and prompt dependencies; AI branches are not statistically independent simply because they use different sessions.

## 3. Specify a gate before running it
For each claim, define the domain, assumptions, quantitative success criterion, competing explanations, controls and failure conditions. Start with an exact or small executable test. A numerical experiment supports only its tested domain; extrapolation requires an additional argument.

## 4. Audit and integrate
An audit should attempt to reproduce the result, check units and signs when relevant, examine boundary cases and hidden assumptions, and search for a rival explanation. Record evidence and limitations in the claim ledger. Classify claims as conjectured, supported within a specified benchmark, proved within stated assumptions, falsified, or unresolved. Reserve proved for an argument actually established under its hypotheses.

## 5. Preserve correction history
Produce a delta checkpoint rather than rewriting old files. Record parent checkpoint, changed files, correction reason, tests, outcomes, and next obligation. Include hashes of original files where available. Distinguish an integrity check (bytes unchanged) from a scientific validity check (claims justified).

## 6. Allocate scarce resources
Spend effort first on tests that discriminate competing hypotheses. Use exact arithmetic or small controlled benchmarks before costly simulation, cache verified intermediates, and use explicit stop conditions. When a computation cannot be reproduced, downgrade the status instead of filling missing evidence with plausible narrative.

## Apply the methods together
Use [research islands](islands-methodology.md) for persistent subproblems and [recursive exploration](recursive-exploration.md) for repeated search and resource allocation. Follow the [combined workflow](unified-methodology.md) when deciding whether to refine an existing island, audit a connection, or introduce a genuinely new question.

## 7. Prepare a public release
Review every file, filename, metadata field and dependency for confidential content. Publish only deliberately selected, general-purpose materials and synthetic examples. Do not include private prompts, source data, original research archives or unapproved results. Confirm applicable redistribution permissions before licensing third-party material.
