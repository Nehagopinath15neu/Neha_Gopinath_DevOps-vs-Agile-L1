#!/usr/bin/env python3
"""
generate_deliverables.py

Generates the two required deliverables for the "Agile vs DevOps" assignment:
  1. A comparison table (3 key differences between Agile and DevOps)
  2. A scenario explanation (an Agile communication bottleneck vs
     a DevOps deployment bottleneck)

Run:
    python3 generate_deliverables.py

Output:
    Prints both deliverables to stdout and writes them to
    output/comparison_table.md and output/scenario.md
"""

import os
from datetime import datetime, timezone

OUTPUT_DIR = "output"

COMPARISON_TABLE = """\
| # | Aspect | Agile (Software Development) | DevOps (Deployment & Operations) |
|---|--------|-------------------------------|-----------------------------------|
| 1 | Primary focus | Iterative, incremental delivery of working software through short sprints and continuous stakeholder feedback | Continuous integration, delivery, and operation of software in production, with automated, repeatable release pipelines |
| 2 | Who collaborates | Bridges the gap between business/product stakeholders and the development team (Product Owner, Scrum Master, Devs) | Bridges the gap between development and IT operations/infrastructure teams (Dev, Ops, SRE, QA) |
| 3 | Success metrics | Sprint velocity, story points completed, working software increments, backlog burndown | Deployment frequency, lead time for changes, mean time to recovery (MTTR), change failure rate |
"""

SCENARIO = """\
## Scenario 1: Agile solves a communication bottleneck

A team is building the checkout page for an e-commerce site. The product
owner emails feature requirements to the developers, but the emails get
buried, requirements change mid-week, and nobody notices until the
developer demos a checkout flow that no longer matches what the business
actually wants. Two weeks of work has to be reworked.

**How Agile fixes it:** By running short sprints with a daily stand-up,
a sprint planning session, and a sprint review/demo, the product owner
and developers stay in continuous, structured contact. Misunderstandings
about requirements surface within a day (stand-up) instead of at the end
of a multi-week cycle, and the sprint review gives the business a chance
to redirect the team before more time is wasted.

## Scenario 2: DevOps solves a deployment bottleneck

The checkout feature is finished and tested by the developers, but
releasing it requires manually configuring servers, coordinating a
maintenance window with the operations team, and hand-copying build
artifacts to production. The ops team wasn't looped in early, the
handoff takes two weeks, and the manual server configuration step
causes an outage on release night because a config value was set
incorrectly by hand.

**How DevOps fixes it:** An automated CI/CD pipeline builds, tests, and
packages the code the moment it's merged, and infrastructure-as-code
(e.g., Terraform/Ansible) applies server configuration consistently
every time, removing manual steps. Deployments become frequent, small,
and low-risk instead of a rare, high-stakes event, and Dev and Ops share
the same pipeline and monitoring dashboards instead of handing work
off blind.
"""


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    print(f"[{timestamp}] Starting deliverable generation...\n")

    table_path = os.path.join(OUTPUT_DIR, "comparison_table.md")
    with open(table_path, "w") as f:
        f.write("# Agile vs DevOps: 3 Key Differences\n\n")
        f.write(COMPARISON_TABLE)
    print(f"[{timestamp}] Wrote comparison table -> {table_path}")
    print("\n--- COMPARISON TABLE ---\n")
    print(COMPARISON_TABLE)

    scenario_path = os.path.join(OUTPUT_DIR, "scenario.md")
    with open(scenario_path, "w") as f:
        f.write("# Bottleneck Scenarios: Agile vs DevOps\n\n")
        f.write(SCENARIO)
    print(f"[{timestamp}] Wrote scenario explanation -> {scenario_path}")
    print("\n--- SCENARIO EXPLANATION ---\n")
    print(SCENARIO)

    print(f"[{timestamp}] Deliverable generation complete. "
          f"2 files written to '{OUTPUT_DIR}/'.")


if __name__ == "__main__":
    main()