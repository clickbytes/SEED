"""Enumerate finite, ordered expression templates without evaluating them."""

import argparse
import json
from itertools import permutations


def trees(operands, binary, unary, budget):
    if budget:
        for expression in trees(operands, binary, unary, budget - 1):
            for operation in unary:
                yield (operation, expression)
    if len(operands) == 1 and budget == 0:
        yield (operands[0],)
    for split in range(1, len(operands)):
        for left_budget in range(budget + 1):
            for left in trees(operands[:split], binary, unary, left_budget):
                for right in trees(operands[split:], binary, unary, budget-left_budget):
                    for operation in binary:
                        yield (operation, left, right)


def canonical(expression):
    operation, *children = expression
    children = [canonical(child) for child in children]
    if operation in {"+", "*"}:
        children.sort()
    return (operation, *children)


def catalogue(operands, binary, unary, unary_budget, max_generated):
    unique = set()
    generated = 0
    for ordering in permutations(operands):
        for budget in range(unary_budget + 1):
            for expression in trees(ordering, binary, unary, budget):
                generated += 1
                if generated > max_generated:
                    raise ValueError(f"generated expression budget exceeded ({max_generated})")
                unique.add(canonical(expression))
    return {"generated": generated, "duplicates": generated - len(unique),
            "variants": sorted(unique)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operands", nargs="+")
    parser.add_argument("--binary", nargs="+", required=True, choices=["+", "-", "*", "/", "@", "pow"])
    parser.add_argument("--unary", nargs="+", default=[], choices=["inv", "log", "exp", "neg"])
    parser.add_argument("--unary-budget", type=int, default=0)
    parser.add_argument("--max-generated", type=int, required=True)
    args = parser.parse_args()
    if args.unary_budget < 0 or args.max_generated < 1:
        parser.error("unary budget must be nonnegative and total budget must be positive")
    if args.unary_budget and not args.unary:
        parser.error("a positive unary budget requires at least one unary operation")
    if any(not operand.isidentifier() for operand in args.operands):
        parser.error("operands must be identifiers")
    try:
        result = catalogue(args.operands, tuple(dict.fromkeys(args.binary)),
                           tuple(dict.fromkeys(args.unary)), args.unary_budget, args.max_generated)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
