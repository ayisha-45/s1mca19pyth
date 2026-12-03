class rectangle:
    def __init__(self,l,w):
        self.__length=l
        self.__width=w
    def area(self):
        return self.__length*self.__width
    def __lt__(self,other):
        return self.area()<other.area()
r1=rectangle(4,7)
r2=rectangle(4,10)
print("Is rectangle 1 area less than rectangle 2?")
print(r1<r2)
