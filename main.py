from rectangle import area, perimeter
import circle
import _3D_graphics.sphere
from _3D_graphics.cuboid import*
print("--Rectangle--")
l=int(input("Enter the length: "))
b=int(input("Enter the breadth: "))
a1=area(l,b)
p1=perimeter(l,b)
print("Area of rectangle= ",a1)
print("Perimeter of rectangle= ",p1)

print("--Circle--")
rc=float(input("Enter the radius: "))
a2=circle.area(rc)
p2=circle.perimeter(rc)
print("Area of circle= ",a2)
print("Perimeter of circle= ",p2)

print("--Cuboid--")
lc=int(input("Enter the length: "))
bc=int(input("Enter the breadth: "))
hc=int(input("Enter the height: "))
a3=cuarea(lc,bc,hc)
p3=cuperimeter(lc,bc,hc)
print("Area of cuboid= ",a3)
print("Perimeter of cuboid= ",p3)

print("--Sphere--")
rs=float(input("Enter the radius: "))
a4=_3D_graphics.sphere.area(rs)
p4=_3D_graphics.sphere.perimeter(rs)
print("Area of sphere= ",a4)
print("Perimeter of sphere= ",p4)

