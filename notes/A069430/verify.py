"""A complete state and recurrence check for A069430. Python 3.9+."""
from collections import Counter
from itertools import product

COLUMNS = list(product(range(2),repeat=4))
Q = [1,-19,98,-180,80,16]
P = [0,7,-45,88,-40,-8]


def advance(state,col):
    # Old and new frontier have vertex numbers 0..3 and 4..7.
    groups = [{v} for v in range(8)]

    def merge(a,b):
        union = groups[a] | groups[b]
        for v in union:
            groups[v] = union
    marks = [0]*8
    marks[4],marks[7] = 1,2
    if state:
        old,labels,boundaries = state
        marks[:4] = boundaries
        for i in range(4):
            merge(i,labels[i])
            if old[i]==col[i]:
                merge(i,i+4)
    for i in range(4,7):
        if col[i-4]==col[i-3]:
            merge(i,i+1)
    links,flags = [],[]
    for i in range(4,8):
        links.append(min(j-4 for j in groups[i] if j>=4))
        flag = 0
        for v in groups[i]:
            flag |= marks[v]
        if flag==3:
            return None
        flags.append(flag)
    return col,tuple(links),tuple(flags)


def no_crossing(board):
    # Independent full-board flood fill from all top-row cells.
    todo = [(0,j) for j in range(len(board))]
    seen = set(todo)
    for i,j in todo:
        if i==3:
            return False
        for u,v in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
            if (0<=u<4 and 0<=v<len(board) and (u,v) not in seen
                    and board[j][i]==board[v][u]):
                todo.append((u,v))
                seen.add((u,v))
    return True


def verify():
    init = Counter(t for col in COLUMNS if col[0]==0
                   if (t:=advance(None,col)) is not None)
    states = list(init)
    edges = {}
    for s in states:
        edges[s] = [t for col in COLUMNS if (t:=advance(s,col)) is not None]
        for t in edges[s]:
            if t not in states:
                states.append(t)
    size = len(states)
    print("states", size, "transitions", sum(map(len,edges.values())))
    v = init
    a = [0]
    for n in range(1,6+size):
        a.append(sum(v.values()))
        if n<=3:
            assert a[-1]==sum(no_crossing(b) for b in product(COLUMNS,repeat=n)
                              if b[0][0]==0)
        w = Counter()
        for s,count in v.items():
            for t in edges[s]:
                w[t] += count
        v = w
    assert a[1:7]==[7,88,1074,13002,157058,1896074]
    residuals = [sum(q*a[n-j] for j,q in enumerate(Q) if j<=n)
                 for n in range(len(a))]
    assert residuals==P+[0]*size
    print("numerator", P, "zero tests", size)

    # Exhibit a small-prime coprimality certificate.
    def trim(poly,p):
        v = [x%p for x in poly]
        while v and v[-1]==0:
            v.pop()
        return v

    def coprime(p):
        x,y = trim(P,p),trim(Q,p)
        if len(y)!=len(Q):
            return False
        while y:
            while len(x)>=len(y):
                c = x[-1]*pow(y[-1],-1,p)
                for i,b in enumerate(reversed(y)):
                    x[-i-1] -= c*b
                x = trim(x,p)
            x,y = y,x
        return len(x)==1
    print("coprime modulo", next(p for p in (3,5,7,11,13,17) if coprime(p)))


if __name__=="__main__":
    verify()
