marks={}

x=int(input("enter marks of phy: "))
marks.update({"phy": x})

y=int(input("enter marks of math: "))
marks.update({"math": y})

z=int(input("enter marks of bio: "))
marks.update({"bio": z})

print(marks)