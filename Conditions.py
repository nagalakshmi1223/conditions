#if - condition by using comparision operators
'''a=10
if a<20:
    print("True")'''

'''a=10
if a>20:
    print("True")'''

'''a=10
b=20
if a>b:
    print("True")'''
'''a=10
b=20
if a<b:
    print("True")'''

'''a=10
b=20
if a<b:
    print("Russia")'''

'''a=10
b=20
if a<=b:
    print("Russia")'''
'''a=10
b=20
if a>=b:
    print("Russia")'''
'''a=10
b=20
if a!=b:
    print("Russia")'''
'''a=10
b=20
if a==b:
    print("Russia")''' #we use '=" to assign the value and "==" is used for comparision.
'''a=int(input("enter a value"))
b=int(input("enter b value"))
if a>b:
    print("greater")'''
'''a=int(input("enter a value"))
b=int(input("enter b value"))
if a<=b:
    print("greater")''' # in "<=" means either one condition true we get the condition true.
'''a=input("data")
if a=="python":
    print("true")'''
'''a=input("data")
if a!="python":
    print("true")'''
    
'''a="python"
if a=="python":
    print("true")'''
#if-condition by using logical operators
'''a=2
b=4
if a<b and b>a:
    print("true")'''
'''a=2
b=4
if a<b and b>a:
    print("true")'''
'''a=5
b=7
if a<=b and b>=a:
    print("true")'''

'''a=5
b=7
if a<=b or b>=a:
    print("true")'''

'''a=5
b=7
if a<b or b>a:
    print("true")'''

'''a=5
b=7
if a!=b or b<=a:
    print("true")'''

'''a=5
b=7
if not b>=a:
    print("true")'''

'''a=5
b=7
if not b<=a:
    print("true")'''

'''a=5
b=7
if not b>=a and b>a:
    print("true")'''
'''a=5
b=7
if not b==a and b<a:
    print("true")'''
'''a=5
b=7
if not b<a or a<b:
    print("true")'''
'''a=5
b=7
if not b>=a or a<b:
    print("true")'''
'''a=4
b=9
if not a<b or a!=b:
    print("true")'''
# if condition by using identity operators
#is,is not
'''a=3
if type(a) is int:
    print("it is int")'''
'''a=3
if type(a) is not int:
    print("it is int")'''
'''a=int(input("enter the value"))
if type(a) is int:
    print("true")'''
'''a=3.4
if type(a) is float:
    print("it is float")'''
'''a=3.4
if type(a) is not float:
    print("it is float")'''
'''a=float(input("enter a value"))
if type(a) is float:
              print("true")'''
'''a="naga"
if type(a) is str:
    print("it is string")'''

'''a="naga"
if type(a) is not str:
    print("it is string")'''

'''a=input("enter data")
if type(a) is str:
    print("true")'''
#if-condition by using membership operators
#in,not in
#in membership operators we not pass run time input .rather than "first give a list later give the user input values".you not give like this it will raise an error.
'''a=[10,20,30,40,50]
if 50 in a:
    print("true")'''
'''a=[10,20,30,40,50]
if 10 not in a:
    print("true")'''
'''a=int(input("enter a value"))
if 50 in a:
    print("true")'''#error
'''a=[4,5,6,7,8,9,10]
b=int(input("value"))
if b in a:
    print("true")'''

'''a=[4,5,6,7,8,9,10]
b=int(input("value"))
if b not in a:
    print("true")'''
#if-else conditions by using comparision operators
'''a=2
b=4
if a<b:
    print("true")
else:
    print("false")'''
'''a=2
b=4
if a>b:
    print("true")
else:
    print("false")'''
'''a=int(input("value"))
b=int(input("value"))
if a>=b:
    print("true")
else:
    print("false")'''#by after condition we give "indentation"(spases)before print rather than it will raise a indentation error.
#and also we give spaces after if , else like conditions because these are keywords and these keywords are displayed in orange color.
'''a=3
b=5
if a==b:
    print("true")
else:
    print("false")'''
'''a=4
b=5
if a!=b:
    print("true")
else:
    print("false")'''
#if-else conditions by using logical operators
'''a=5
b=8
if a<b and b>a:
    print("true")
else:
    print("false")'''
'''a=4
b=2
if a>b and b>a:
    print("true")
else:
    print("false")'''
'''a=int(input("enter a value"))
b=int(input("enter a value"))
if a==b and a!=b:
    print("true")
else:
    print("false")'''
'''a=6
b=9
if a<b or a==b:
    print("true")
else:
    print("false")'''
'''a=6
b=8
if a<=b or a>=b:
    print("true")
else:
    print("false")'''
'''a=int(input("enter value1"))
b=int(input("enter value2"))
if a==b or a!=b:
    print("true")
else:
    print("false")'''
'''a=7
b=7
if not a!=b:
    print("true")
else:
    print("false")'''
'''a=4
b=6
if not a<b and a>b:
    print("true")
else:
    print("false")'''
'''a=int(input("enter the a value"))
b=int(input("enter the b value"))
if not a==b:
    print("true")
else:
    print("false")'''
#if-else conditions by using identity operators
#is , is not
'''a=4
b=4
c=7
if type(a,b,c) is int:
    print(" a and b and c are integers")
else:
    print("both a,b,c are not integers")'''#error we can pass only one variable in type()
'''a=5
if type(a) is int:
    print("a is an integer")
else:
    print("a is not an integer")'''

'''a="guva"
if type(a) is str:
    print("a is a string")
else:
    print("not a string")'''
'''a=True
if type(a) is bool:
    print("a is a boolean")
else:
    print("not a boolean")'''
'''a=5.3
if type(a) is not float:
    print("true")
else:
    print("false")'''
'''a=int(input("enter a value"))
if type(a) is int:
    print("true")
else:
    print("false")'''
#if-else conditions by using membership operators
#in, not in
'''a=[1,2,3,4,5]
if 5 in a:
    print("true")
else:
    print("false")'''
'''a=[6,7,8,9,10]
if 11 not in a:
    print("true")
else:
    print("false")'''
'''a=[45,76,98,43,76]
b=int(input("enter a value"))
if b in a:
    print("true")
else:
    print("false")'''
#if-elif-else by using comparision operators
'''a=2
b=5
if a<b:
    print("less")
elif b>a:
    print("greater")
else:
    print("true")'''#the first condition is true .so it stops on the first condition.it coming to the next condition .once the first condition is not satisfied the it come to the next condition and prints that value only.
'''a=2
b=5
if a>b:
    print("less")
elif b>a:
    print("greater")
else:
    print("true")'''
'''a=2
b=5
if a==b:
    print("less")
elif b<a:
    print("greater")
else:
    print("true")'''
#multiple elif
'''a=2
b=5
if a>b:
    print("less")
elif b==a:
    print("greater")
elif a!=b:
    print("not equal")
else:
    print("true")'''
#if-elif-else bu using logical operators
'''a=3
b=6
if a<b and b>a:
    print("greater")
elif a!=b or a<b:
    print("not equal")
else:
    print("false")'''
'''a=3
b=6
if a>b and b>a:
    print("greater")
elif a!=b or a<b:
    print("not equal")
else:
    print("false")'''
'''a=3
b=6
if a>b and b>a:
    print("greater")
elif a==b or a>=b:
    print("not equal")
elif not a>b:
    print("not greater")
else:
    print("false")'''
#if-elif-else by using identity operators
'''a=2
b=4
if type(a) is int:
    print("integer")
elif type(b) is int:
    print("integer")
else:
    print("string")'''
'''a=4
b=2
if type(a) is bool:
    print("bool")
elif type(b) is str:
    print("string")
elif type(b) is not str:
    print("not a string")
else:
    print("false")'''
#if-elif-else bu using membership operators
'''a=[1,2,3,4,5,6]
if 3 in a:
    print("yes")
elif 3 not in a:
    print("no")
else:
    print("no number")'''

'''a=[1,2,3,4,5,6]
if 9 in a:
    print("yes")
elif 3 not in a:
    print("no")
elif 2 in a:
    print("yes 2 in the list")
else:
    print("no number")'''
#multiple-if in thos it prints the all o/p's which are satisfies the conditions
'''a=3
b=5
if a<b:
    print("less")
if b>a:
    print("greater")'''

'''a=4
b=5
if a==b:
    print("true")
if a>=b:
    print("false")
if a!=b:
    print("not equal")'''
'''a=int(input("enter a value"))
b=int(input("enter a value"))
if a<b:
    print("less")
if b>a:
    print("greater")
if a!=b:
    print("not equal")
if a==b:
    print("equal")'''
#multiple if by using logical operators
'''a=5
b=6
if a<b and b>a:
    print("true")
if a<=b and b>=a:
    print("true")
if a>b or b>a:
    print("true")
if not a==b:
    print("true")'''
#multiple if by using identity operators
'''a=5
b=3.8
if type(a) is int:
    print("success")
if type(a) is bool:
    print("not success")
if type(b) is not int:
    print("true")'''
#multiple if by using membership operators
'''a=[1,2,3,4,5,6]
if 1 in a:
    print("yes")
if 3 in a:
    print("true")
if 8 not in a:
    print("success")
if 3 not in a:
    print("false")'''
#Nested if (first condition satifis then it go the next condition)
'''a=6
b=8
if a<b:
    print("less")
    if a!=b:   #it will give in the after print because it is nested if so you give inside the block.
        print("not equal")'''
'''a=6
b=8
if a>b:
    print("less")
    if a!=b:   #it will give in the after print because it is nested if so you give inside the block.
        print("not equal")'''#only by satisfying first condition then only it will go to the next condition otherwise it not prints anything.
'''a=6
b=8
if a<b:
    print("less")
    if a!=b:   #it will give in the after print because it is nested if so you give inside the block.
        print("not equal")
    else:
        print("true")'''
'''a=4        
b=8
if a>b:
    print("less")
    if a!=b:   #it will give in the after print because it is nested if so you give inside the block.
        print("not equal")
    else:
        print("true")'''
'''a=6
b=8
if a>b:
    print("less")
    if a!=b:
        print("greater")
else:
    print("true")'''
'''a=6
b=8
if a>b:
    print("less")
    if a!=b:
        print("greater")
    else:
        print("no")
else:
    print("true")'''
'''a=6
b=8
if a<b:
    print("less")
    if a!=b:
        print("greater")
    elif a<=b:
        print("no")
else:
    print("true")'''
