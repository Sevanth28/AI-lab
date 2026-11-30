def is_variable(x):
    return x.islower()  # variables: x, y, z


def occurs_check(var, term):
    if var == term:
        return True

    if isinstance(term, list):
        return any(occurs_check(var, t) for t in term)

    return False


def unify(x, y, subst={}):
    # Failure condition
    if subst is None:
        return None

    # Identical terms
    elif x == y:
        return subst

    # Variable cases
    elif is_variable(str(x)):
        return unify_var(x, y, subst)

    elif is_variable(str(y)):
        return unify_var(y, x, subst)

    # Compound terms
    elif isinstance(x, list) and isinstance(y, list):
        if len(x) != len(y):
            return None

        for a, b in zip(x, y):
            subst = unify(a, b, subst)

            if subst is None:
                return None

        return subst

    # Constants mismatch
    else:
        return None


def unify_var(var, x, subst):
    if var in subst:
        return unify(subst[var], x, subst)

    elif x in subst:
        return unify(var, subst[x], subst)

    elif occurs_check(var, x):
        return None

    else:
        subst[var] = x
        return subst


# Example 1
term1 = ["Knows", "John", "x"]
term2 = ["Knows", "y", "Bill"]

result = unify(term1, term2, {})
print("Substitution:", result)