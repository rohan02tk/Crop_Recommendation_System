
import pandas as pd
import numpy as np
from sklearn.metrics import classification_report
from sklearn import metrics
import warnings
from tkinter import messagebox

warnings.filterwarnings('ignore')


df = pd.read_csv("crop_recommendation.csv")
features = df[['N', 'P','K','temperature', 'humidity', 'ph', 'rainfall']]
target = df['label']


# Splitting into train and test data

from sklearn.model_selection import train_test_split
Xtrain, Xtest, Ytrain, Ytest = train_test_split(features,target,test_size = 0.2,random_state =2)


##random forest algorith 
from sklearn.ensemble import RandomForestClassifier

RF = RandomForestClassifier(n_estimators=20, random_state=0)
RF.fit(Xtrain,Ytrain)

predicted_values = RF.predict(Xtest)

x = metrics.accuracy_score(Ytest, predicted_values)

print("RF's Accuracy is: {:.2f} ".format(x*100))

print(classification_report(Ytest,predicted_values))



from tkinter import *
from PIL import Image,ImageTk
global root
root = Tk()
root.title('Crop Recommendation window')
root.geometry('1500x750')
img=Image.open("a.jpg")
img=img.resize((1500,750))
bg=ImageTk.PhotoImage(img)


lbl=Label(root,image=bg)
lbl.place(x=0,y=0)

label = Label( root, text = 'Crop Recommendation System',font=('arial',24,'bold'),bd=20,background="#CDD954")
label.place(x=300,y=10)



label_1 = Label(root, text ='Nitrogen (N)',font=("Helvetica", 18),background="#CDD954",width=15,height=1)
label_1.place(x=150,y=100)
    
Entry_1= Entry(root,font=("Helvetica", 18),justify=CENTER,width=20,bd=4,relief="groove",bg="#CDD954",fg="black",highlightthickness=1,highlightbackground="#999",highlightcolor="#4CAF50")
Entry_1.place(x=450,y=100)



label_2 = Label(root, text ='Phosporus (P)',font=("Helvetica", 18),background="#CDD954",width=15,height=1)
label_2.place(x=150,y=160)
    
Entry_2 = Entry(root,font=("Helvetica", 18),justify=CENTER,width=20,bd=4,relief="groove",bg="#CDD954",fg="black",highlightthickness=1,highlightbackground="#999",highlightcolor="#4CAF50")
Entry_2.place(x=450,y=160)
   

    
label_3 = Label(root, text ='Pottasium (K)',font=("Helvetica", 18),background="#CDD954",width=15,height=1)
label_3.place(x=150,y=220)
    
Entry_3 = Entry(root,font=("Helvetica", 18),justify=CENTER,width=20,bd=4,relief="groove",bg="#CDD954",fg="black",highlightthickness=1,highlightbackground="#999",highlightcolor="#4CAF50")
Entry_3.place(x=450,y=220)



label_4 = Label(root, text ='Temperature (T)',font=("Helvetica", 18),background="#CDD954",width=15,height=1)
label_4.place(x=150,y=280)
    
Entry_4= Entry(root,font=("Helvetica", 18),justify=CENTER,width=20,bd=4,relief="groove",bg="#CDD954",fg="black",highlightthickness=1,highlightbackground="#999",highlightcolor="#4CAF50")
Entry_4.place(x=450,y=280)



label_5 = Label(root, text ='Humidity',font=("Helvetica", 18),background="#CDD954",width=15,height=1)
label_5.place(x=150,y=340)
    
Entry_5 = Entry(root,font=("Helvetica", 18),justify=CENTER,width=20,bd=4,relief="groove",bg="#CDD954",fg="black",highlightthickness=1,highlightbackground="#999",highlightcolor="#4CAF50")
Entry_5.place(x=450,y=340)



label_6 = Label(root, text ='ph value',font=("Helvetica", 18),background="#CDD954",width=15,height=1)
label_6.place(x=150,y=400)
    
Entry_6 = Entry(root,font=("Helvetica", 18),justify=CENTER,width=20,bd=4,relief="groove",bg="#CDD954",fg="black",highlightthickness=1,highlightbackground="#999",highlightcolor="#4CAF50")
Entry_6.place(x=450,y=400)



label_7 = Label(root, text ='Rainfall',font=("Helvetica", 18),background="#CDD954",width=15,height=1)
label_7.place(x=150,y=460)
    
Entry_7 = Entry(root,font=("Helvetica", 18),justify=CENTER,width=20,bd=4,relief="groove",bg="#CDD954",fg="black",highlightthickness=1,highlightbackground="#999",highlightcolor="#4CAF50")
Entry_7.place(x=450,y=460)

def acc():
    image = Image.open("result.jpg")
    image = image.resize((300, 300), Image.ANTIALIAS)
    img = ImageTk.PhotoImage(image)  
    global panel1
    panel1 = Button(root10, image=img,command=close_acc)
    panel1.image = img
    panel1.place(x=575,y=220)
def clear_out():
    out_img.destroy()
    output.configure(text="")
    Entry_1.delete(0,END)
    Entry_2.delete(0,END)
    Entry_3.delete(0,END)
    Entry_4.delete(0,END)
    Entry_5.delete(0,END)
    Entry_6.delete(0,END)
    Entry_7.delete(0,END)
    

def predict():
    N = Entry_1.get()
    P = Entry_2.get()
    K = Entry_3.get()
    temperature = Entry_4.get()
    humidity = Entry_5.get()
    ph = Entry_6.get()
    rainfall = Entry_7.get()

    # Validation for empty fields
    if N == "":
        messagebox.showerror("Input Error", "Nitrogen (N) must be entered")
        return
    if P == "":
        messagebox.showerror("Input Error", "Phosphorus (P) must be entered")
        return
    if K == "":
        messagebox.showerror("Input Error", "Potassium (K) must be entered")
        return
    if temperature == "":
        messagebox.showerror("Input Error", "Temperature must be entered")
        return
    if humidity == "":
        messagebox.showerror("Input Error", "Humidity must be entered")
        return
    if ph == "":
        messagebox.showerror("Input Error", "pH value must be entered")
        return
    if rainfall == "":
        messagebox.showerror("Input Error", "Rainfall must be entered")
        return

    # If all fields are valid, run prediction
    out = RF.predict([[float(N), float(P), float(K), float(temperature), float(humidity), float(ph), float(rainfall)]])
    print(out[0])
    output.configure(text=" You Want To Grow " + str(out[0]))

    res_img = Image.open("result\\" + str(out[0]) + ".jpg")
    res_img = res_img.resize((300, 300), Image.LANCZOS)
    bgg = ImageTk.PhotoImage(res_img)

    global out_img
    out_img = Button(root, image=bgg, command=clear_out)
    out_img.image = bgg
    out_img.place(x=800, y=100)

    
    
def reset_fields():
    Entry_1.delete(0, END)
    Entry_2.delete(0, END)
    Entry_3.delete(0, END)
    Entry_4.delete(0, END)
    Entry_5.delete(0, END)
    Entry_6.delete(0, END)
    Entry_7.delete(0, END)
    output.configure(text="")
    try:
        out_img.destroy()
    except:
        pass
  
   

b1 = Button(root, text = 'Predict',font=("Helvetica", 18),background="#3737F1",command = predict)
b1.place(x=150,y=550)

b2 = Button(root, text='Reset', font=("Helvetica", 18), background="#FF5733", command=reset_fields)
b2.place(x=300, y=550)
    

output = Label(root,font=("Helvetica", 18),justify=CENTER,width=25,bd=4,relief="groove",bg="#CDD954",fg="black",highlightthickness=1,highlightbackground="#999",highlightcolor="#4CAF50")
output.place(x=450,y=550)



root.mainloop()






#############################################################################################################






