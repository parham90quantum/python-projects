import json
import random

find_error_in_fond_file=0
fond_file=False
file_json_is_empty=False
users_in_dict=False
ufl=[]
l=[]
p3=0
p1=0
p4=0
p5=[]


print('Hello and welcome to the Mini (Recommendation System).')



try:
    file_object=open('./users.json','r')

    file_object.close()
except FileNotFoundError:
    find_error_in_fond_file+=1

if find_error_in_fond_file==0:
    file_object=open('./users.json','r')
    content=file_object.read()
    if not content=='':
        content2=content.replace(' ','')
        content2=content2.replace('\n','')
        content2=content2.replace('{','')
        content2=content2.replace('}','')
        if content2=='':
            file_json_is_empty=True
        if file_json_is_empty==True:
            users={
                "Ali": [
                    "Inception",
                    "Matrix"
                ],
                "Sara": [
                    "Titanic",
                    "Inception"
                ],
                "Par": [
                    "Matrix",
                    "Inception",
                    "Interstellar"
                ],
                "Parham": [
                    "One-punch Man",
                    "Inception",
                    "Interstellar"
                ]
            }
        else:
            users=json.loads(content)
    file_object.close()
    fond_file=True

name=input("Enter your name: ")
name=name.strip().title()
if name in users.keys():
    users_in_dict=True

if users_in_dict==False:
    for _ in range(3):
        uf=input('Enter a favorite movie:\n')
        ufl.append(uf)
    file=open('./users.json','w')

    users.update({name:ufl})

    json_content=json.dumps(users)
    file.write(json_content)
    file.close()
else:
    ufl=users[name]

check_ufl=str(ufl)
check_ufl=check_ufl.replace("'",'')
check_ufl=check_ufl.replace("[",'')
check_ufl=check_ufl.replace("]",'')
check_ufl=check_ufl.replace(" ",'')
if check_ufl=='':
    print('''We're sorry, but you haven't entered any movie types in the (Import your favorite movies) section...''')

users2=users
users2.pop(name)
for i in users2:
    for p2 in users2[i]:
        if p2 in ufl:
            p1+=1
    l.append((p1,i))
    p1=0
    p3+=1
    if p3==len(users2):
        break

l.sort(reverse=True)
best_match=l[0][1]


print(f'The user is similar to {l[0][1]} and you have {l[0][0]} things in common.')

par={}
par1=ufl
par2=users[best_match]

for i in par1:
    for ii in par2:
        if ii==i:
            par2.remove(i)

if len(par2)==1:
    par2=str(par2)
    par2=par2.replace("['",'')
    par2=par2.replace("']",'')
    print('Recommended movie for you:',par2)
elif len(par2)==0:
    print('''I'm sorry, but I don't have any suggestions for you.''')
else:
    p=par2
    p4=random.randint(0,len(p)-1)
    print('Recommended movie for you:',p[p4])