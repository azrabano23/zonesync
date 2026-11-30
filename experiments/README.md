# experiments/ · Lead: Azra (protocols), Jesse (harness)

One folder per experiment: `YYYY-MM-DD_short-name/` with
- `protocol.md`: question (which RQ), door setting, duration, tests, what counts as success
- `plan.json`: test plan the harness ran
- `notes.md`: what happened, anything that went wrong
- link to raw data on the team Drive

| RQ | Question |
|---|---|
| RQ1 | How much does causal-recovery accuracy degrade going from 1 zone to 4 coupled zones? |
| RQ2 | How many intervention hours for a given accuracy, and how much do adjacency/lag priors and batching save? |
| RQ3 | Does control on the validated graph save measurable energy vs. a fixed schedule at matched comfort? |
| RQ4 (stretch) | Can the controller detect when the graph changes (door opens) and re-validate only affected zones? |
