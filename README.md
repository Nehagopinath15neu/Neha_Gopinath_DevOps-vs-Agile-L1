# Neha_Gopinath_DevOps-vs-Agile-L1

## Problem Statement

Agile and DevOps are often confused as the same thing because both aim to
deliver software faster and more reliably, but they solve different
problems: Agile focuses on how a *development team* builds software
iteratively with tight feedback from the business, while DevOps focuses on
how that software gets *deployed and operated* reliably once it's built.
This assignment demonstrates that distinction by:

1. Producing a comparison table of 3 key differences between Agile and
  DevOps.
2. Writing a short scenario showing a communication bottleneck Agile
  solves, and a deployment bottleneck DevOps solves.



## Steps Followed

1. Identified three axes on which Agile and DevOps genuinely differ
  (primary focus, who collaborates, success metrics) rather than
   superficial ones, since both practices overlap heavily on
   "iteration" and "feedback."
2. Wrote `generate_deliverables.py`, a small Python script that defines
  the comparison table and the two scenarios as data, writes each to
   its own Markdown file under `output/`, and prints them to stdout.
3. Ran the script (`python3 generate_deliverables.py`) and captured its
  console output to `run.log` using `tee`, so the run is reproducible
   and auditable.
4. Verified the two generated files (`output/comparison_table.md`,
  `output/scenario.md`) match the intended content.



## Output

Running the script produces:

- `output/comparison_table.md` — the 3-row Agile vs DevOps comparison
table.
- `output/scenario.md` — the two-part scenario (Agile communication
bottleneck, DevOps deployment bottleneck).
- `run.log` — console log of the script execution, showing timestamps
and confirmation that both files were written successfully.



### Comparison Table (summary)


| #   | Aspect           | Agile                                    | DevOps                                                     |
| --- | ---------------- | ---------------------------------------- | ---------------------------------------------------------- |
| 1   | Primary focus    | Iterative software delivery via sprints  | Continuous integration/delivery & operation                |
| 2   | Who collaborates | Business/product owner ↔ developers      | Developers ↔ operations/infrastructure                     |
| 3   | Success metrics  | Velocity, story points, backlog burndown | Deployment frequency, lead time, MTTR, change failure rate |




### Scenario (summary)

- **Agile bottleneck:** Requirements drift because feedback only happens
at the end of a long cycle → solved by daily stand-ups + sprint
reviews giving continuous business feedback.
- **DevOps bottleneck:** A manual, uncoordinated release process causes
delays and an outage → solved by an automated CI/CD pipeline and
infrastructure-as-code that make deployment repeatable and low-risk.



## Files in This Submission

```
devops-assignment/
├── README.md                    # this file
├── generate_deliverables.py     # script (code)
├── run.log                      # execution log
└── output/
    ├── comparison_table.md      # deliverable 1
    └── scenario.md              # deliverable 2
```

