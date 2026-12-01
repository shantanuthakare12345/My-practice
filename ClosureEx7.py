#Program for Demonstrating the Functionality of Closure
#ClosureEx7.py
a=100  # Here 'a' is Called Global Variable
def   getval():
	a=10 # Here a is Local Variable to getval() and  non-local variable to updateval()
	def  updateval(): # Inner Function 
		nonlocal a
		print("Outer Function : Non-Local a Val=",a)
		a=a+1
		print("Non-Local Val of after Increment=",a)
		print("Global Variable a=",globals()['a'])
	return updateval

#main program
upv=getval()
for i in range(1,6):
	upv()


