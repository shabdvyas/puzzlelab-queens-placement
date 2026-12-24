def solve(n=8):
    solutions=[]; cols=set(); diag1=set(); diag2=set(); placement=[]
    def search(row):
        if row==n: solutions.append(tuple(placement)); return
        for col in range(n):
            if col in cols or row-col in diag1 or row+col in diag2: continue
            cols.add(col); diag1.add(row-col); diag2.add(row+col); placement.append(col)
            search(row+1)
            cols.remove(col); diag1.remove(row-col); diag2.remove(row+col); placement.pop()
    search(0); return solutions
def main():
    solutions=solve(8); first=solutions[0]
    for col in first: print(' '.join('Q' if c==col else '.' for c in range(8)))
    print(f'Total 8-queens solutions: {len(solutions)}')
    assert len(solutions)==92 and len(set(first))==8
    print('Self-check passed: exactly 92 solutions exist for n=8.')
if __name__=='__main__': main()
