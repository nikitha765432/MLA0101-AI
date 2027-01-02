import heapq
# segment: (seconds, metres, risk)
E={('P','A'):(20,20,.1),('A','B'):(25,25,.6),('B','W'):(20,20,.2),
   ('A','C'):(35,35,.1),('C','W'):(35,35,.1),('A','L'):(10,8,.2),
   ('L','W'):(70,10,.2)}
W={'routine':(1,100,.5),'urgent':(3,40,.2)}  # time, risk, distance

def plan(s,g,mode,blocked):
    wt,wr,wd=W[mode]; q=[(0,s,[s])]; seen=set()
    while q:
        c,n,path=heapq.heappop(q)
        if n==g: return path
        if n in seen: continue
        seen.add(n)
        for (a,b),(t,d,r) in E.items():
            if frozenset((a,b)) in blocked: continue
            for x,y in ((a,b),(b,a)):
                if x==n and y not in seen:
                    heapq.heappush(q,(c+wt*t+wr*r+wd*d,y,path+[y]))

def edge(a,b): return E.get((a,b)) or E[(b,a)]

def run(name,mode,deadline,hidden=()):
    hidden={frozenset(h) for h in hidden}; known=set()
    pos='P'; trace=['P']; T=D=R=replans=0
    first=plan(pos,'W',mode,known); path=first
    while pos!='W':
        if path is None: break
        nxt=path[1]
        if frozenset((pos,nxt)) in hidden:
            known.add(frozenset((pos,nxt))); replans+=1; T+=5
            path=plan(pos,'W',mode,known); continue
        t,d,r=edge(pos,nxt); T+=t; D+=d; R+=r
        pos=nxt; trace.append(pos); path=path[1:]
    print(name,first,trace,T,D,round(R,2),replans,
          pos=='W', pos=='W' and T<=deadline)

run('TC1','routine',120)
run('TC2','routine',120,[('A','C')])
run('TC3','urgent',70)
run('TC4','urgent',70,[('A','B'),('A','C'),('A','L')])
