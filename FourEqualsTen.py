import tkinter as tk

main = tk.Tk()
main.title("4=10")
screen_width = main.winfo_screenwidth()
screen_height = main.winfo_screenheight()
main.geometry(f"{screen_width}x{screen_height}+0+0")

PosiblesParentesis = [(0, 8), (0, 6), (0, 4), (2, 6), (2, 8), (4, 8)]
numeros = ['1', '2', '3', '4']
signos = ['+', '-', '/', '*']
malos = [False] * 4
PsblsNums = []
PsblsSgns = []
completos = []
NotValid = []

def validate_input(char):
    # Allow only digits (0-9)
    return char.isdigit() 

EntryNums = []
NumsActuales = tk.Label(main, text="Los números actuales son:  ")

for c in range(4):
    validate_cmd = (main.register(validate_input), '%S')
    ActNum = tk.Entry(main, validate='key', validatecommand=validate_cmd)
    EntryNums.append(ActNum)
    EntryNums[c].pack(pady=5)  
    NumsActuales["text"]+=f"{numeros[c]}  "  

def InNums():        
    NumsActuales["text"]="Los números actuales son:  "   
    for c in range(4):
        numeros[c] = EntryNums[c].get()          
        NumsActuales["text"]+=f"{numeros[c]}  "  
       
GetNumbers = tk.Button(main, text="Confirma números", command=InNums)
GetNumbers.pack()
NumsActuales.pack()

def evaluate_expression(expression):
    try:
        result = eval(expression)
        return result
    except Exception as e:
        return f"Error: {e}"

def nums(opciones, cadena):        
    if len(cadena) == 4:
        PsblsNums.append(cadena)
        return
    for c in range(len(opciones)):
        quedan = opciones[:c] + opciones[c+1:]
        nums(quedan, cadena + opciones[c])    

def sgns(cadena):        
    if len(cadena) == 3:
        PsblsSgns.append(cadena)
        return
    for c in range(len(signos)):
        if malos[c] == False:
            sgns(cadena+signos[c])        

def juntar():
    completos.clear()
    for par in PosiblesParentesis:        
        nuevo = [""]*9
        nuevo[par[0]]='('
        nuevo[par[1]]=')'        
        pos = 0
        for num in PsblsNums:            
            for op in PsblsSgns:                    
                PosNum = 0
                PosSgn = 0
                while pos <= 8:
                    if nuevo[pos] == '(' or nuevo[pos] == ')':
                        pos+=1
                    if PosNum < len(num):
                        nuevo[pos]=num[PosNum]
                    if pos == 8:
                        break
                    if nuevo[pos+1] == '(' or nuevo[pos+1] == ')':
                        pos+=1
                    if PosSgn < len(op):
                        nuevo[pos+1]=op[PosSgn]
                    pos+=2
                    PosNum+=1
                    PosSgn+=1          
                pos=0                
                r=""
                for c in nuevo:
                    r+=c
                completos.append(r)

botones = []
for i in range(4):
    button = tk.Button(main, text=signos[i], command=lambda i=i: toggle(i))
    button.config(bg="green")
    button.pack(pady=5)
    botones.append(button)

# Create labels to display state
labels = []
for i in range(4):
    label = tk.Label(main, text="OFF", fg="red")
    labels.append(label)

def toggle(index):
    malos[index] = not malos[index]
    update_labels()

def update_labels():
    for i, label in enumerate(labels):
        label.config(text="OFF" if malos[i] else "ON", fg="red" if malos[i] else "green")
        botones[i].config(bg="red" if malos[i] else "green")

Res = tk.Label(main, wraplength=screen_width-10)
cant = tk.Label(main, text="", font='calibri')

def GetResult():        
    Psble=False    
    PsblsNums.clear()
    nums(numeros, "")
    PsblsSgns.clear()
    sgns("")    
    juntar()
    Res["text"]=""
    for act in completos:
        if evaluate_expression(act) == 10:
            Psble=True
            Res["text"]+=f"{act}   "

    if not Psble:
        Res["text"]="No es posible"
    else:
        cant["text"]=str(len(Res["text"]))

ResBtn = tk.Button(main, text="Genera Resultado", command=GetResult)
ResBtn.pack()
cant.pack()
Res.pack()

main.mainloop()