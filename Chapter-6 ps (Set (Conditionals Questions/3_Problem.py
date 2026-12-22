p1 = "make a lot of money"
p2 = " buy now"
p3 = "subcribe this"
p4 = "click this"

massage = input("enter the commnet:")

if((p1 in  massage) or (p2 in massage) or (p3 in massage) or (p4 in massage)):
    print("this comment is a spam")

else:
    print("ths comment is not spam")    