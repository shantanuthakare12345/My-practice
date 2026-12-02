#Program for Demonstrating the Functionality of Closure
#ClosureEx8.py
a=100  # Here Global Variable
def  fun1(b):  # Here 'b' is Called Formal Parameter in Outer Function
	c=10   # Here c is Called nonlocal variable
	def fun2(d):# Here 'd' is called formal Parameter in Inner Function--Closure
		nonlocal c
		e=1 # Here e is called Local variable
		print("Global Var a={}\n FP of Outer Fun b={}\n Non-Local Var={} \n FP of Inner Fun={} \nLocal Var of Inner fun={}".format(a,b,c,d,e))
		c=c+1
	return fun2

#Main Program
fn2=fun1(50) # Outer Function Call
fn2(1000) # Inner Function call---Closure
fn2(1000) # Inner Function call---Closure
