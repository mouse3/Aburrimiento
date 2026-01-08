from time import sleep
from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout


"""
Ya tengo hecha una pantalla, me falta hacer las demás. Qué le pongo a cada una????
"""



"""
class SecondScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

class ThirdScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

class FourthScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

class FifthScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
"""

class ScrButton(Button):
    def __init__(self, screen, n_pantalla="main", direccion = 'up', **kwargs):# n_pantalla = goal = El "objetivo" o la pantalla destinada, ej: "main"
        # Direccion indica hacia donde va la transición de cambio de pantalla
        super().__init__(**kwargs)
        self.screen = screen
        self.direccion = direccion
        self.n_pantalla = n_pantalla
    def on_press(self):
        self.screen.manager.transition.direction = self.direccion   # Qué es esto?
        self.screen.manager.current = self.n_pantalla               # Y esto?
        #return super().on_press()                                  # Por qué no se retorna nada?

    """
    def on_press(self, funcion):
        Qué es esto?
        self.screen.manager.transition.direction = self.direction
        self.screen.manager.current = self.goal

        Pseudo-código de como debería funcionar.
        While True:
            if is_pressed:
                funcion()
            else: 
                pass
            sleep(0.02)
    """


class Mainscre(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        txt = Label(text = "Selecciona la pantalla a mostrar")
        Verlayout = BoxLayout(orientation = "vertical", padding = 8, spacing = 0)
        Horlayout = BoxLayout()
        Verlayout.add_widget(ScrButton(self, direccion='up', text="primera"))
        Verlayout.add_widget(txt)
        Horlayout.add_widget(Verlayout)
        self.add_widget(Horlayout)
        # Pq no se hace así?
        #self.add_widget(Verlayout)
        #self.add_widget(Horlayout)

class MyApp(App):
    def build(self):
        Screenman = ScreenManager()
        Screenman.add_widget(Mainscre(name="Main"))
        #Screenman.add_widget(SecondScr(name="Segunda"))
        #Screenman.add_widget(ThirdScr(name="Tercera"))
        #Screenman.add_widget(FourthScr(name="Cuarta"))
        #Screenman.add_widget(FifthScr(name="Quinta"))
        return Screenman
app = MyApp()
app.run() 