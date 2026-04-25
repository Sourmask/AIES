sol = []

for c in range(0,10):
    for r in range(1,10):
        if r == c: continue

        for o in range(0,10):
            if o in (c,r): continue

            for s in range(0,10):
                if s in (c,r,o): continue

                for a in range(0,10):
                    if a in (c,r,o,s): continue

                    for d in range(0,10):
                        if d in (c,r,o,s,a): continue

                        for n in range(0,10):
                            if n in (c,r,o,s,a,d): continue

                            for g in range(0,10):
                                if g in (c,r,o,s,a,d,n): continue

                                for e in range(0,10):
                                    if e in (c,r,o,s,a,d,n,g): continue

                                    cross  = c*10000 + r*1000 + o*100 + s*10 + s
                                    roads  = r*10000 + o*1000 + a*100 + d*10 + s
                                    danger = d*100000 + a*10000 + n*1000 + g*100 + e*10 + r

                                    if cross + roads == danger:
                                        sol.append((cross, roads, danger))
                                        print("Solution:", cross, "+", roads, "=", danger)

print("All solutions:", sol)