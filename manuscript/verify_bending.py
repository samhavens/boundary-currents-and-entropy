"""Integer polynomial identity certificate for the bending theorem, Python 3."""
def product(A, B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]

def evaluate(d,t):
    m = [d-1-2*i for i in range(d)]
    h = [(5*x**3-(3*d*d-7)*x) * (-1 if d == 5 else 1) for x in m]
    twice_a = -34 if d == 5 else 17-3*d*d
    N = [[0]*d for _ in m]
    for i in range(d):
        N[i][i] = m[i]*t
        if i+1<d:
            N[i][i+1] = i+1
            N[i+1][i] = d-1-i
    S = product(N,N)
    F = product(S,S)
    W = [[2*F[i][j]+twice_a*(1+t*t)*S[i][j] for j in range(d)] for i in range(d)]
    lhs = sum((h[i]-h[j])*W[i][j]*W[j][i] for i in range(d) for j in range(i+1,d))
    x = d*d - 36
    A,B,D,E = (847+542*x+15*x*x, 160259+12514*x+255*x*x,
               300575+16174*x+207*x*x, 913+26*x+9*x*x)
    if d == 5:
        A,B,D,E = (4*33,4*891,-4*1287,4*363)
    rhs = 4*d*(d*d-1)*(d*d-4)*(d*d-9)*(A+2*B*t*t+D*t**4+8*E*t**6)
    if 1155*lhs != rhs:
        raise ArithmeticError((d,t,1155*lhs,rhs))

for d in range(5,19):
    for t in range(4):
        evaluate(d,t)
print("Exact identities checked at all 56 interpolation points.")
