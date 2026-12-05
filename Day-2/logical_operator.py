#logical operators (and,or,not) = used to check if two or more conditional statement is true

temp = int(input("What is the temperature outside?: "))

if not(temp >= 0 and temp <=30):
    print("the temperature is bad today!")
    print("stay at home!")    
elif not(temp < 0 or temp > 30):
    print("The temperature is good today!")
    print("Go outside bro!")

# kalau suhunya lebih atau kurang dari 30 dan 0 maka temperature is bad
# kalau ada di rentan 0-30 temperature is good