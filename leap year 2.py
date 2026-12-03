import datetime
year1=datetime.date.today().year
print("Current year : ",year1)
year2=int(input("Enter the last year : "))
print("Leap years from ",year1," to ",year2," are : ")
for i in range(year1,year2+1):
    if(i%4==0 and i%100!=0) or (i%400==0):
        print(i)
