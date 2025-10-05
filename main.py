son1=int(input("Sonni kiriting: "))
if son1>0:
    print("Son mafiy")
elif son1<0:
    print("Son manfiy")
elif son1==0:
    print("Son 0 ga teng")
age=int(input('Yoshingizni kiriting: '))
if age >= 18:
    print("Siz balog'at yoshidasiz")
else:
    print('Sizning yoshingiz tog\'ri kelmaydi!')
text=int(input("Sonni kiriting: "))
text1=int(input("Sonni kiriting: "))
if text>text1:
    print(f"{text}>{text1}")
elif text<text1:
    print(f"{text}<{text1}")
baho=int(input("Bahoingizni kiriting (1 dan 5 gacha): "))
if baho==5:
    print("A'lo")
elif baho==4:
    print("Yaxshi")
elif baho==3:
    print("Boladi")
elif baho==2:
    print("Yomon")
elif baho==1:
    print("Juda yomon")
else :
    print("'Siz xato bahoni kiritgansiz!")
login=int(input('Loginingizni kiriting: ')) 
parol=int(input("Parolingizni kiriting: ")) 
if login==12345 and parol==2013:
    print('Xush kelibsiz!')
else:
    print("Login yoki parol notog'ri berilgan!")