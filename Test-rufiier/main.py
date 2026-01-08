from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout

from instructions import txt_instruction


#Pantalla 1 (Instrucciones)
class InstrScr(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)

        layout_vertical = BoxLayout(orientation='vertical', padding=8, spacing=8)

        text_home = Label(text=txt_instruction)
        self.btn = Button(text='Iniciar', size_hint=(0.3, 0.2), pos_hint={'center_x': 0.5})
        self.btn.bind(on_press=self.next)
        #Input aqui
        layout_vertical.add_widget(text_home)
        layout_vertical.add_widget(self.btn)

        self.add_widget(layout_vertical)

    def next(self, *args):
        self.manager.current = "check1"


#Pantalla 2 pulso
class PulseScr(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)

        layout = BoxLayout(orientation="vertical", padding=8, spacing=8)
        layout.add_widget(Label(text="Pantalla de pulso 1"))
        #Input aqui
        btn = Button(text="Siguiente", size_hint=(0.3, 0.2), pos_hint={'center_x': 0.5})
        btn.bind(on_press=self.next)
        layout.add_widget(btn)

        self.add_widget(layout)

    def next(self, *args):
        self.manager.current = "check2"


#Pantalla 3 pulso
class PulseScr2(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)

        layout = BoxLayout(orientation="vertical", padding=8, spacing=8)
        layout.add_widget(Label(text="Pantalla de pulso 2"))
        #Input aqui

        btn = Button(text="Siguiente", size_hint=(0.3, 0.2), pos_hint={'center_x': 0.5})
        btn.bind(on_press=self.next)
        layout.add_widget(btn)

        self.add_widget(layout)

    def next(self, *args):
        self.manager.current = "Check 3"


#Pantalla 3 pulso
class PulseScr2(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)

        layout = BoxLayout(orientation="vertical", padding=8, spacing=8)
        layout.add_widget(Label(text="Pantalla de pulso 2"))

        btn = Button(text="Siguiente", size_hint=(0.3, 0.2), pos_hint={'center_x': 0.5})
        btn.bind(on_press=self.next)
        layout.add_widget(btn)

        self.add_widget(layout)

    def next(self, *args):
        self.manager.current = "resultados"


#Pantalla 4 resultado
class Result(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)

        layout = BoxLayout(orientation="vertical", padding=8, spacing=8)
        layout.add_widget(Label(text="Resultados"))

        btn = Button(text="Volver al inicio", size_hint=(0.3, 0.2), pos_hint={'center_x': 0.5})
        btn.bind(on_press=self.before)
        layout.add_widget(btn)

        self.add_widget(layout)

    def before(self, *args):
        self.manager.current = "inicio"


#Pantalla extra HeartCheck
"""
class HeartCheck(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)

        layout = BoxLayout(orientation="vertical", padding=8, spacing=8)
        layout.add_widget(Label(text="Comprobación final"))

        btn = Button(text="Finalizar")
        btn.bind()
        layout.add_widget(btn)

        self.add_widget(layout)
"""

class MyApp(App):
    def build(self):
        Screenman = ScreenManager()
        Screenman.add_widget(InstrScr(name="inicio"))
        Screenman.add_widget(PulseScr(name="check1"))
        Screenman.add_widget(PulseScr2(name="check2"))
        Screenman.add_widget(PulseScr2(name="check3"))
        Screenman.add_widget(Result(name="resultados"))
        return Screenman


if __name__ == "__main__":
    app = MyApp()
    app.run()
