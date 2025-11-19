import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import matplotlib.pyplot as plt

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

#definition for the color of the bar. 
#If the UE is above 10 the bar is green, if the UE is in 8 to 10 so the bar is orange and finaly if the bar is below 8 the bar is red.
def get_color(value):  
    if value > 10 :
        return 'green' 
    elif value > 8 :
        return 'orange' 
    else :
        return 'red'


def action():
    notess={}
    for i, note in enumerate(matiere):
        nota=sai.get()
        if nota !="":
            notess[note]=float(nota)
        
    print(notess)
    moyen1=0
    ue1=0

    moyen2=0
    ue2=0

    moyen3=0
    ue3=0
    for element in notes:
    
            if notess[element]!=0 :
        
                if coef_ue1[element]!=0 :
                    moyen1 += coef_ue1[element]
                    ue1 += notess[element]*coef_ue1[element]

                if coef_ue2[element]!=0 :
                    moyen2 += coef_ue2[element]
                    ue2 += notess[element]*coef_ue2[element]
            
                if coef_ue3[element]!=0 :
                    moyen3 += coef_ue3[element]
                    ue3 += notess[element]*coef_ue3[element]

    #This calculed the average for the UE
    print(moyen1)
    print(moyen2)
    print(moyen3)
    print(ue1)
    print(ue2)
    print(ue3)
    
    if moyen1 !=0 :
        total1= ue1 / moyen1
    if moyen2 !=0 :
        total2= ue2 / moyen2
    if moyen3 !=0 :
        total3= ue3 / moyen3
        
    print(total1)
    print(total2)
    print(total3)
    
    colors= [get_color(val) for val in [total1,total2,total3]]

    
    plt.bar(['A','B','C'],[total1,total2,total3], color=colors)
    plt.savefig ("Graphic.png")


def actionfinish():
    #Finaly this do a graph with the 3 UE and the good colors
    
    fnbis=tk.Toplevel()
    fnbis.title("Résultat")
    fnbis.geometry("800x640")


    img=Image.open("Graphic.png")
    img=img.resize((600, 400))
    photo=ImageTk.PhotoImage(img)

    canvas=tk.Canvas(fnbis,width=600,height=400)
    canvas.pack()
    canvas.create_image(0, 0, image=photo, anchor="nw")

    canvas.image = photo

matiere=['R101','R102','R103','R104','R105','R106','R107','R108','R109','R110','R111','R112','R113','R114','R115',
'SAE11','SAE12','SAE13','SAE14','SAE15','SAE16']
#------------------------------------------------------------------------------------------------------------------------------------------

fn=tk.Tk()
fn.title("Insertion d'image")
fn.geometry("800x640")
frm=ttk.Frame(fn)
frm.grid()


#Insertion d'une zone de saisie 
notes={}
for i, mat in enumerate(matiere):
    
    eti=ttk.Label(frm,text=f"{mat}:").grid(column=0, row=i, pady=2)
    sai=ttk.Entry(frm)
    sai.grid(column=1, row=i, pady=2)
    notes[mat]=sai.get()
    

mon_bouton=ttk.Button(frm,text="Valider",command=action).grid(column=1, row=21, pady=2)
mon_boutonfinish=ttk.Button(frm,text="Finish",command=actionfinish).grid(column=1, row=22,pady=2)

#------------------------------------------------------------------------------------------------------------------------------------------


fn.mainloop()
