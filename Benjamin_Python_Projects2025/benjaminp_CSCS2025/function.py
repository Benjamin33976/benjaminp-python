
def result():
    Base = float (input(f"Enter the the top base of the trapezoid:"))
    Base2 = float (input(f"Enter the bottom base of the trapeziod:"))
    Height = float (input(f"Enter the height of the trapezoid:"))
    Area = (((Base + Base2) / 2) * Height)
    print ("The area of the trapezoid is: ", Area)
    return Area

if __name__ == "__main__":
    result()    









