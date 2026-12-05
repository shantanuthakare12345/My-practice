#Program  for Demonstrating closures
#ClosureEx11.py
a1=1000  # Here 'a1' is Global Variable
def  Fun1():
	print("I am from Outer Function:")
	a=10 # here 'a' is called Non-Local Variable to Fun1--Outer function
	def Fun2(b):
		global a1
		nonlocal a
		c=a+b+a1
		print("\tGlobal a={}  Non-Local a={}  b={}  c={}".format(a1,a,b,c))
		a=a+1
		a1=a1+1
	return Fun2
#Main Program
fn2=Fun1()
for i in range(1,6):
	fn2(100+i)