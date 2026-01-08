from kivy.uix.label import Label

class Seconds(Label):
    def __init__(self, **wargs):
        #super().__init__(**kwargs) #Esto lo da Vscode de default 
        self.current = current 
        self.total = total
        
    
    def restart(self, total, **kwargs):
        pass
    def start(self):
        self.current
        self.total
        pass
    
    def change(self, dt):
        pass