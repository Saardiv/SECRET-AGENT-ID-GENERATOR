name=input("Name:")
age=int(input("Age:"))
scl=input("Secret Letter:")

def title():
    print('========= SECRET AGENT ID GENERATOR =========')
title()

print("Name Length:",len(name))
print("First Character:",name[0])
print("Last Character:",name[-1])
print("First 3 Characters:",name[0:3])
print("Last 2 Characters:",name[-2:])

found=False
for ch in name:
    if ch==scl:
        print("MATCH FOUND")
        found=True
if found:
    print("Total Matches:",name.count(scl))

def cri():
    print("========= AGE CATEGORY =========")
cri()

def category(age):
    if age<13:
        return "Age Category: Child"
    elif age>=13 and age<=19:
        return "Age Category: Teenager"
    else:
        return "Age Category: Adult"
print(category(age))

def co():
    print("========== AGENT CODE ==========")
co()

print("Agent Code:",name[0],age,name[-1])

x=3
while x>0:
    print(x)
    x-=1
    if x==0:
        print("AGENT ACTIVATED")

def fi():
    print("========= FINAL REPORT =========")
fi()
def ag(name,scl,found):
    print("Agent:",name)
    print("Secret Matches:",name.count(scl))
ag(name,scl,found)
if age<13:
    print("Category: Child")
elif age>=13 and age<=19:
    print("Category: Teenager")
else:
    print("Category: Adult")
print("Name Length:",len(name))
if found:
    print("Secret Matches:",name.count(scl))
print("Agent Code:",name[0],age,name[-1])


