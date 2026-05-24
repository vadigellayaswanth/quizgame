print("Hi welcome to my quiz game ")
print("rules:enter only small letters")

a=input("Do you want to play the quiz game").lower()
if a != "yes":
    quit()

print("lets play the quiz")
count=0
incount=0
ans=input("what is meant by cpu").lower()
if ans=="central processing unit":
    count+=1
    print("correct")

else:
    print("incorrect")
    incount+=1


ans=input("what is national bird of india").lower()
if ans=="peacock":
    count+=1
    print("correct")

else:
    print("incorrect")
    incount+=1


ans=input("who is prime minister of india").lower()
if ans=="narendra modi":
    count+=1
    print("correct")

else:
    print("incorrect")
    incount+=1


ans=input("what is gpu").lower()
if ans=="graphical processing unit":
    count+=1
    print("correct")

else:
    print("incorrect")
    incount+=1

print(f"no of questions correct: {count} and no questions incorrect are: {incount}")
