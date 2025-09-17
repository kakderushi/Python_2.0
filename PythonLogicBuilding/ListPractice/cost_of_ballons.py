def min_ballon_cost():
    t=int(input().strip())
    result=[]
    
    for _ in range(t):
        #input cost of green and purple ballons
        cost_green, cost_purple=map(int,input().strip().split())
        
        # input for participants
        n=int(input().strip())
        
        
        #initialize problem solved counters
        problem1_solved=0
        problem2_solved=0
        
        # procesez each participants solved problems
        for _ in range(n):
            p1,p2=map(int,input().strip().split())
            problem1_solved+=p1
            problem2_solved+=p2
            
        #calculate the two possible costss
        cost1=(problem1_solved*cost_green)+(problem2_solved*cost_purple)
        cost2=(problem1_solved*cost_purple)+(problem2_solved*cost_green)
        
        # Append the minimum cost
        result.append(min(cost1,cost2))
        
        #output all results
        for res in result:
            print(res)
              
# call the function
min_ballon_cost()