def rep(d, m, y):
    r = {}
    t = 0
    c = 0
    for x in d:
        if x[3] != m or x[4] != y:
            continue
        k = x[1]
        if k not in r:
            r[k] = [0, 0, 0]
        a = x[2]
        if x[5] == "cr":
            a = -a
        r[k][0] += a
        r[k][1] += 1
        if a > r[k][2]:
            r[k][2] = a
        t += a
        c += 1
    o = []
    for k in sorted(r):
        v = r[k]
        f = "H" if v[0] > 50000 else ("M" if v[0] > 10000 else "L")
        o.append({"team": k, "net": v[0], "n": v[1], "max": v[2], "band": f})
    return {"rows": o, "total": t, "count": c,
            "avg": (t // c) if c else 0}
