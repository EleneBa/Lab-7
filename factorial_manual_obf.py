def f(x):
 if x<0:raise ValueError("x<0")
 y=1
 for z in range(1,x+1):y*=z
 return y

print(f(5))
