# Recursive exploration under constraints

A general-purpose strategy for deciding what to investigate next when time, computation, and access to AI models are limited.

## An exploration round

1. **Explore:** identify a small set of competing approaches to the current question. Include a skeptical alternative and a minimal baseline.
2. **Select:** compare the approaches using predeclared evidence gates, cost, feasibility and discriminating power. Favor affordable decisive tests over costly tests that cannot distinguish alternatives. A cheap but invalid result never outranks a valid one.
3. **Consolidate:** preserve the supported results, unresolved conditions, rejected paths and reusable checks. Integrate only when the compatibility and verification requirements are met.
4. **Expand:** if the current options cannot resolve a documented bottleneck, formulate a new investigative question or method. Examples include changing the representation, adding an independent control, or developing a different verification procedure. Expansion is not automatic and must be justified by the bottleneck.
5. **Repeat:** reuse useful checks and procedures on the next bounded question, while revalidating their assumptions and applicability.

An unresolved question is a legitimate stopping point. Never turn resource exhaustion into a claim of closure.

## Allocating resources

For each candidate test record estimated cost, the question it could resolve, prerequisite evidence, and the failure or inconclusive outcome. First satisfy correctness and safety requirements; then prioritize tests that can discriminate between alternatives within the budget. Use a small pilot to calibrate estimates. Reallocate resources when evidence changes rather than following a fixed exploration schedule.

## Avoiding circular validation

Record which models, data, prompts and assumptions are shared. A second AI response is not independent experimental evidence. Require an exact calculation, independent derivation, executable test or other appropriate evidence for substantive claims.

The round structure is an organizational heuristic, not a theorem, a physical model or a guaranteed optimization algorithm. Its value must be assessed through transparent practical outcomes. See the [exploration record](../templates/exploration-round.md).
