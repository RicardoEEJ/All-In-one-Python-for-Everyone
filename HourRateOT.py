hw = input ("Enter the amount of hours worked:")
rph = input ("Enter the rate per hour:")
h = float (hw)
r = float (rph) 
if h>40:
    print ("overtime")
    overtime = (h-40)*(r*0.5)
    regular = (h*r)
    print (overtime+regular)
        
else : print ("regular", h*r)