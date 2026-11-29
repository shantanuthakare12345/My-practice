#Program for Demonstrating the Functionality of Closure
#ClosureEx6.py
a=100  # Here 'a' is Called Global Variable
def   getval():
	a=10 # Here a is Local Variable to getval() and  non-local variable to updateval()
	def  updateval(): # Inner Function 
		global a
		print("Outer Function : a Val=",a)
		a=a+1
		print("Val of a=",a)
	return updateval

#main program
upv=getval()
for i in range(1,6):
	upv()


