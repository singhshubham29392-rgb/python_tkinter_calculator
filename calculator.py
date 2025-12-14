from tkinter import *

first_number=second_number=operator=None

def get_digit(digit):
    current = result_label['text']
    new = current+str(digit)
    result_label.config(text=new)

def clear():
    result_label.config(text=" ")

def get_operator(op):
    global first_number,operator
    first_number = int(result_label['text'])
    operator = op
    result_label.config(text=" ")

def backspace():
    current = result_label['text']
    new = current[:-1]
    result_label.config(text=new)

def result():
    global first_number,operator
    second_number = int(result_label['text'])
    if (operator == "+"):
        result_label.config(text=str(first_number+second_number))
    elif(operator =="-"):
        result_label.config(text=str(first_number-second_number))
    elif(operator =="*"):
        result_label.config(text=str(first_number*second_number))
    else:
        if(second_number==0):
            result_label.config(text="Error")
        else:
            result_label.config(text=str(round(first_number/second_number)))


calculator =  Tk()
calculator.geometry("200x340")
calculator.resizable(0,0)
calculator.title("calculator")
calculator.config(background="black")

result_label = Label(calculator,text=" ",bg="black",fg="white",font=("arial",20,"bold"))
result_label.grid(row=0,column=0,columnspan=20,pady=(25,10),sticky='w')
cross = Button(calculator,text="0",command=backspace).grid(row=0,column=3)


btn7 = Button(calculator,text="7",font=("arial",25,"bold"),command= lambda :get_digit(7)).grid(row=1,column=0)
btn8 = Button(calculator,text="8",font=("arial",25,"bold"),command= lambda :get_digit(8)).grid(row=1,column=1)
btn9 = Button(calculator,text="9",font=("arial",25,"bold"),command= lambda :get_digit(9)).grid(row=1,column=2)
btn_add = Button(calculator,text="+",font=("arial",25,"bold"),command= lambda :get_operator("+")).grid(row=1,column=3)
btn4 = Button(calculator,text="4",font=("arial",25,"bold"),command= lambda :get_digit(4)).grid(row=2,column=0)
btn5 = Button(calculator,text="5",font=("arial",25,"bold"),command= lambda :get_digit(5)).grid(row=2,column=1)
btn6 = Button(calculator,text="6",font=("arial",25,"bold"),command= lambda :get_digit(6)).grid(row=2,column=2)
btn_sub = Button(calculator,text=" -",font=("arial",25,"bold"),command= lambda :get_operator("-")).grid(row=2,column=3)
btn1 = Button(calculator,text="1",font=("arial",25,"bold"),command= lambda :get_digit(1)).grid(row=3,column=0)
btn2 = Button(calculator,text="2",font=("arial",25,"bold"),command= lambda :get_digit(2)).grid(row=3,column=1)
btn3 = Button(calculator,text="3",font=("arial",25,"bold"),command= lambda :get_digit(3)).grid(row=3,column=2)
btn_mul = Button(calculator,text="x",font=("arial",25,"bold"),command= lambda :get_operator("*")).grid(row=3,column=3)
btn_clear = Button(calculator,text="clear",font=("arial",10),padx=6,pady=20,command=clear).grid(row=4,column=0)
btn0 = Button(calculator,text="0",font=("arial",25,"bold"),command= lambda :get_digit(0)).grid(row=4,column=1)
btn_equal = Button(calculator,text="=",font=("arial",25,"bold"),command=result).grid(row=4,column=2)
btn_div = Button(calculator,text=" /",font=("arial",25,"bold"),command= lambda :get_operator("/")).grid(row=4,column=3)





calculator.mainloop()