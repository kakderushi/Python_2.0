
# *args
def fun(*args):
    return sum(args)

print(fun(1,2,3,4,5))
print(fun(2,3,5))


#kwargs example
def fun(**kwargs):
    for k, val in kwargs.items():
        print(k,val)
        
fun(a=1,b=2,c=3)