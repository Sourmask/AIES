sol = []

for s in range(0,10):   # leading ≠ 0
    for e in range(0,10):
        if e == s: continue

        for n in range(0,10):
            if n in (s,e): continue

            for d in range(0,10):
                if d in (s,e,n): continue

                for m in range(0,10):   # leading ≠ 0
                    if m in (s,e,n,d): continue

                    for o in range(0,10):
                        if o in (s,e,n,d,m): continue

                        for r in range(0,10):
                            if r in (s,e,n,d,m,o): continue

                            for y in range(0,10):
                                if y in (s,e,n,d,m,o,r): continue

                                send  = s*1000 + e*100 + n*10 + d
                                more  = m*1000 + o*100 + r*10 + e
                                money = m*10000 + o*1000 + n*100 + e*10 + y

                                if send + more == money:
                                    print("Solution:")
                                    print("S=",s,"E=",e,"N=",n,"D=",d)
                                    print("M=",m,"O=",o,"R=",r,"Y=",y)
                                    print(send, "+", more, "=", money)
                                    sol.append((send, more, money))

print("All solutions:", sol)