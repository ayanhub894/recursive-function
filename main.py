def function_1(n): 
   global iterations 
   iterations = n 
   if n  > 0:  
      for i in range(iterations): 
        print("Codingal")  
        function_1(int(n/2))
        function_1(int(n/3))   
      return n 
    
function_1(10)   
print("This is function 1")
print("In function 1 no matter what input you give it would not vreate an infinite loop") 
print(f"Time complexity of function 1 is {iterations} iterations")

def function_2(n): 
     
    if n <= 1:   
      print("Codingal2") 
    function_2(n-1)  
print("This is function 2")    
print("if you give 0 or 1 or less it would create an infinite function") 
print("number of iteartions is infinite")
function_2(0)
     