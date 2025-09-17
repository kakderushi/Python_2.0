
 def solve(n, d):
        dm=str(d)
        ans=[]
        
        if d>n:
            ans.append(-1)
            return ans
        for i in range(0,n+1):
            a=str(i)
            if str(d) in a:
                ans.append(i)
        return ans
            
n=int(input())
d=int(input())
res=solve(n,d)
print(res)


