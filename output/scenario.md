# Bottleneck Scenarios: Agile vs DevOps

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
