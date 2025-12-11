import arithmatic as ar
import geometry as geo
from geometry import calc_rect_peri
from geometry import calc_rect_area

print("hello world")
num1=int (input("Enter num1:"))
num2=int (input("Enter num2:"))

len=int(input("Enter length:"))
br=int(input("Enter breadth:"))

ar.add(num1,num2)
ar.sub(num1,num2)
ar.mul(num1,num2)
ar.div(num1,num2)

geo.calc_rect_area(len,br)
geo.calc_rect_peri(len,br)
