# SEED research workflow

Start with [the research map](docs/research-map.md), [the prediction register](docs/predictions.md), and [the handoff](handoff.md). The map gives each lead a current status, the evidence behind it, and an action capable of changing that status.

1. Pick a lead and define a discriminating observable. Register the allowed operations, domain, uncertainty model, trial budget, controls, and failure criterion before a new scored search.
2. Generate combinations, permutations, compositions and branches explicitly. Preserve order for noncommuting operations. Deduplicate only when equivalence holds under the registered assumptions. Log the generated, rejected, equivalent and scored counts when applicable.
3. Use analytic elimination first when it applies. Compare a learning policy with a uniform baseline at the same query budget and an exhaustive reference when feasible. Report arithmetic cost separately if query costs differ.
4. Report milestones in chat during long work. Record positive and negative outcomes, uncertainty and reproduction details. Update the map, probe register, changelog and handoff before closing the round.
5. Run `python scripts/check_research_round.py <iteration>` for a mapped round and `python scripts/audit_docs.py` for the project. An interrupted round carries an explicit status and its next action.

A discovery needs more than 10 net bits after charging trials and model description, robustness to relevant uncertainties, and fresh independent confirmation of a previously registered prediction. See [the framework](docs/framework-core.md) and [the scoring criteria](docs/seed-framework.md).
