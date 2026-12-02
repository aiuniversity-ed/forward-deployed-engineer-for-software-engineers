def compare_results(baseline, current):
    b = {x["id"]:bool(x["passed"]) for x in baseline}
    c = {x["id"]:bool(x["passed"]) for x in current}
    common = sorted(set(b) & set(c))
    return {"compared_cases":len(common),
            "regressions":[i for i in common if b[i] and not c[i]],
            "improvements":[i for i in common if not b[i] and c[i]],
            "unchanged_passes":sum(b[i] and c[i] for i in common),
            "unchanged_failures":sum(not b[i] and not c[i] for i in common)}
