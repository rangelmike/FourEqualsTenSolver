import kivy
from kivy.app import App
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.togglebutton import ToggleButton

PosiblesParentesis = [(0, 8), (0, 6), (0, 4), (2, 6), (2, 8), (4, 8)]
numeros = ['1', '2', '3', '4']
signos = ['+', '-', '/', '*']
malos = [False] * 4
PsblsNums = []
PsblsSgns = []
completos = []
NotValid = []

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

class NumberEntryApp(App):

    def build(self):
        # Anchor layout to center content horizontally and position at the top
        anchor_layout = AnchorLayout(anchor_x='center', anchor_y='top')

        # Box layout for vertical arrangement of widgets
        layout = BoxLayout(orientation='vertical', spacing=10, padding=20)

        # Number entries
        self.num_entries = []
        for _ in range(4):
            num_entry = TextInput(multiline=False, input_filter='int', font_size=20, size_hint=(None, None), size=(100, 40))
            num_entry.bind(text=self.validate_entry)  # Validate on text change
            layout.add_widget(num_entry)
            self.num_entries.append(num_entry)

        # Button to gather numbers
        gather_button = Button(text='Confirma numeros', size_hint=(None, None), size=(200, 50), font_size=20)
        gather_button.bind(on_press=self.gather_numbers)
        layout.add_widget(gather_button)
        
        # Label to display gathered numbers
        self.result_label = Label(text='', font_size=16, size_hint_y=None, height=30)
        layout.add_widget(self.result_label)

        # Toggle buttons        
        self.toggle_buttons = []
        for _ in range(4):
            toggle_btn = ToggleButton(text=signos[_], size_hint=(None, None), size=(100, 50), font_size=16, background_color=(0, 1, 0, 1))
            toggle_btn.bind(on_press=self.update_toggle_color)
            toggle_btn.state='down'
            layout.add_widget(toggle_btn)
            self.toggle_buttons.append(toggle_btn)

        resbtn = Button(text='Generar Respuestas', size_hint=(None, None), size=(200, 50), font_size=20)
        resbtn.bind(on_press=self.GetResult)
        layout.add_widget(resbtn)

        scroll_view = ScrollView(size_hint=(0.8, 0.8), pos_hint={'right':0.9})
        self.Res = Label(text='', font_size=16, size_hint_y=None, size_hint_x=1)        
        scroll_view.add_widget(self.Res)
        layout.add_widget(scroll_view)

        # Add the layout to the anchor layout
        anchor_layout.add_widget(layout)

        return anchor_layout
    
    def GetResult(self, instance):        
        Psble=False    
        spaces = 1
        PsblsNums.clear()
        nums(numeros, "")
        PsblsSgns.clear()
        sgns("")    
        juntar()
        self.Res.text=""
        for act in completos:
            if evaluate_expression(act) == 10:
                Psble=True
                self.Res.text+=f"{act}   "
                if len(self.Res.text) >= spaces*204:
                    self.Res.text+="\n"
                    spaces+=1
        if not Psble:
            self.Res.text="No es posible"

    def validate_entry(self, instance, value):
        # Limit the text input to only numbers 0-9
        if value and not value[-1].isdigit():
            instance.text = value[:-1]

    def gather_numbers(self, instance):
        # Gather numbers from the entries and display        
        numeros.clear()
        for entry in self.num_entries:
            if entry.text:            
                numeros.append(entry.text)
            else:
                # Default to 0 if entry is empty
                numeros.append('0')

        result = ', '.join(numeros)
        self.result_label.text = f'Numeros actuales: {result}'

    def update_toggle_color(self, instance):
        for pos in range(4):
            if instance.text == signos[pos]:
                malos[pos] = not malos[pos]
        # Update toggle button color based on state (pressed or released)
        if instance.state == 'down':  # Button is pressed (on)            
            instance.background_color = (0, 1, 0, 1)  # Green color
        else:  # Button is released (off)
            instance.background_color = (1, 0, 0, 1)  # Red color

if __name__ == '__main__':
    NumberEntryApp().run()
