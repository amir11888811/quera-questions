a=int(input()) 
b=input().split()
c=int(input()) 
d=input().split()
e=int(input()) 
f=input().split()
q=['Saturday', 'Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
n=set(b) | set(d) | set(f)  
h=set(q)-n
print(len(h))