def resolve(clause1, clause2):
    """
    Resolves two clauses and returns resolvents.
    Clause format: frozenset of literals
    Example: {"P", "~Q"}
    """
    resolvents = []

    for literal in clause1:
        complementary = literal[1:] if literal.startswith("~") else "~" + literal

        if complementary in clause2:
            new_clause = (clause1 - {literal}) | (clause2 - {complementary})
            resolvents.append(frozenset(new_clause))

    return resolvents


def resolution(clauses):
    """
    Resolution algorithm for propositional/FOL clauses
    """
    clauses = set(map(frozenset, clauses))

    while True:
        new = set()
        clause_list = list(clauses)

        for i in range(len(clause_list)):
            for j in range(i + 1, len(clause_list)):
                resolvents = resolve(clause_list[i], clause_list[j])

                for r in resolvents:
                    print(f"Resolving {set(clause_list[i])} and {set(clause_list[j])} => {set(r)}")

                    if len(r) == 0:
                        print("\nEmpty clause derived!")
                        return True

                    new.add(r)

        if new.issubset(clauses):
            return False

        clauses |= new


# Example Knowledge Base:
# 1. P ∨ Q
# 2. ¬P
# 3. ¬Q

clauses = [
    {"P", "Q"},
    {"~P"},
    {"~Q"}
]

if resolution(clauses):
    print("\nContradiction found (Knowledge Base is unsatisfiable).")
else:
    print("\nNo contradiction found.")