# bidirectional BFS maze solver
import sys,os
def solve(data):
    parts=data.split()
    if not parts:return ''
    t=int(parts[0]);i=1;out=[]
    for _ in range(t):
        if i>=len(parts):break
        r=int(parts[i]);c=int(parts[i+1]);i+=2
        rows=parts[i:i+r];i+=r
        flat=''.join(rows)
        s=flat.find('S');e=flat.find('E')
        if s<0 or e<0:out.append('-1');continue
        wall=bytearray(1 if ch=='#' else 0 for ch in flat)
        n=r*c
        da=[-1]*n;db=[-1]*n;da[s]=0;db[e]=0
        qa=[s];qb=[e];found=-1
        def expand(q,dist,other):
            nq=[]
            for cur in q:
                d=dist[cur]+1;cc=cur%c
                for nb in (cur-c if cur>=c else -1,cur+c if cur<n-c else -1,cur-1 if cc else -1,cur+1 if cc<c-1 else -1):
                    if nb>=0 and dist[nb]<0 and not wall[nb]:
                        if other[nb]>=0:return None,d+other[nb]
                        dist[nb]=d;nq.append(nb)
            return nq,-1
        while qa and qb and found<0:
            if len(qa)<=len(qb):qa,found=expand(qa,da,db)
            else:qb,found=expand(qb,db,da)
            if qa is None or qb is None:break
        out.append(str(found))
    return '\n'.join(out)+'\n'
def main():
    if os.path.isdir('/input'):
        files=[f for f in os.listdir('/input') if f.endswith('.in')]
        if files:
            os.makedirs('/output',exist_ok=True)
            for f in files:
                with open('/input/'+f) as fh:data=fh.read()
                with open('/output/'+f[:-3]+'.out','w') as fh:fh.write(solve(data))
            return
    sys.stdout.write(solve(sys.stdin.read()))
if __name__=='__main__':main()
