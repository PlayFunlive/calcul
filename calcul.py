
#liste des matieres 'R101','R102','R103','R104','R105','R106','R107','R108','R109','R110','R111','R112','R113','R114','R115',
#         'SAE11','SAE12','SAE13','SAE14','SAE15','SAE16'

note={
    'R101': 0 ,
    'R102': 0 ,
    'R103': 0 ,
    'R104': 0 ,
    'R105': 0 ,
    'R106': 0 ,
    'R107': 0 ,
    'R108': 0 ,
    'R109': 0 ,
    'R110': 0 ,
    'R111': 0 ,
    'R112': 0 ,
    'R113': 0 ,
    'R114': 0 ,
    'R115': 0 ,
   'SAE11': 0 ,
   'SAE12': 0 ,
   'SAE13': 0 ,
   'SAE14': 0 ,
   'SAE15': 0 ,
   'SAE16': 0 ,
}
coef_ue1={
    'R101': 10 ,
    'R102': 10 ,
    'R103': 7 ,
    'R104': 7 ,
    'R105': 0 ,
    'R106': 5 ,
    'R107': 0 ,
    'R108': 6 ,
    'R109': 0 ,
    'R110': 5 ,
    'R111': 4 ,
    'R112': 2 ,
    'R113': 5 ,
    'R114': 5 ,
    'R115': 0 ,
   'SAE11': 20 ,
   'SAE12': 20,
   'SAE13': 0 ,
   'SAE14': 0 ,
   'SAE15': 0 ,
   'SAE16': 7 ,
}
coef_ue2={
    'R101': 4 ,
    'R102': 0 ,
    'R103': 2 ,
    'R104': 8 ,
    'R105': 6 ,
    'R106': 0 ,
    'R107': 0 ,
    'R108': 0 ,
    'R109': 0 ,
    'R110': 5 ,
    'R111': 5 ,
    'R112': 2 ,
    'R113': 9 ,
    'R114': 9 ,
    'R115': 3 ,
   'SAE11': 0 ,
   'SAE12': 0 ,
   'SAE13': 29 ,
   'SAE14': 0 ,
   'SAE15': 0 ,
   'SAE16': 7 ,
}
coef_ue3={
    'R101': 4 ,
    'R102': 0 ,
    'R103': 2 ,
    'R104': 0 ,
    'R105': 0 ,
    'R106': 5 ,
    'R107': 15 ,
    'R108': 6 ,
    'R109': 4 ,
    'R110': 5 ,
    'R111': 5 ,
    'R112': 2 ,
    'R113': 0 ,
    'R114': 0 ,
    'R115': 3 ,
   'SAE11': 0 ,
   'SAE12': 0 ,
   'SAE13': 0 ,
   'SAE14': 20 ,
   'SAE15': 20 ,
   'SAE16': 7 ,
}
moyen1=0
ue1=0
total1=0

moyen2=0
ue2=0
total2=0

moyen3=0
ue3=0
total3=0

for element in note:
    
    if note[element]!=0 :
        
        if coef_ue1[element]!=0 :
            moyen1 += coef_ue1[element]
            ue1 += note[element]*coef_ue1[element]

        if coef_ue2[element]!=0 :
            moyen2 += coef_ue2[element]
            ue2 += note[element]*coef_ue2[element]
            
        if coef_ue3[element]!=0 :
            moyen3 += coef_ue3[element]
            ue3 += note[element]*coef_ue3[element]

if moyen1 !=0 :
    total1= ue1 / moyen1
if moyen2 !=0 :
    total2= ue1 / moyen1
if moyen3 !=0 :
    total3= ue3 / moyen3

print(total1,total2,total3)