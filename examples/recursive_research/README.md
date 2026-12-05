# Synthetic example: planning a small community workshop

This invented, non-scientific example illustrates the workflow without revealing any underlying research.

Three islands address venue accessibility, session scheduling, and registration. A fourth addresses refreshments. A reviewed scheduling/registration interface is accepted in the illustrative ledger; another connection remains proposed until its compatibility can be checked, and a third is rejected. The statuses are fictitious examples, not empirical results.

A recursive round compares a quick constraint checklist with a detailed schedule simulation. The checklist is selected first because it can detect obvious conflicts cheaply. Once those conflicts are cleared, a further timing check is justified. No new island is required simply because another round is performed.

Run from the repository root:

```sh
python tools/island_graph.py examples/recursive_research/islands.json
```

Only accepted connections form groups in the output. Proposed, rejected and stale connections remain recorded but do not connect groups. Groups are a planning aid, not proof that a synthesis is valid.
