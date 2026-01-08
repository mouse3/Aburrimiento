# Temporizador de 15 segundos por 3 veces

# indice = (4*(p1+p2+p3)-200)/10
"""
0 - 5 -> rendimiento óptimo
5,1 - 10 -> aceptable
10,1 - 15 -> insuficiente
15,1 - 20 -> pobre, requiere ev. médica
"""
# windget.bind(value = function_name)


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


class Mainscre(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Verlayout = BoxLayout(orientation = "vertical", padding = 8, spacing = 0)
        Horlayout = BoxLayout()
        Horlayout.add_widget(Verlayout)
        self.add_widget(Horlayout)
        # Pq no se hace así?
        #self.add_widget(Verlayout)
        #self.add_widget(Horlayout)

class Screen_P1(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Verlayout = BoxLayout(orientation = "vertical", padding = 8, spacing = 0)
        Horlayout = BoxLayout()
        Horlayout.add_widget(Verlayout)
        self.add_widget(Horlayout)

class Screen_P2(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Verlayout = BoxLayout(orientation = "vertical", padding = 8, spacing = 0)
        Horlayout = BoxLayout()
        Horlayout.add_widget(Verlayout)
        self.add_widget(Horlayout)

class Screen_P3(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Verlayout = BoxLayout(orientation = "vertical", padding = 8, spacing = 0)
        Horlayout = BoxLayout()
        Horlayout.add_widget(Verlayout)
        self.add_widget(Horlayout)

class Results(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Verlayout = BoxLayout(orientation = "vertical", padding = 8, spacing = 0)
        Horlayout = BoxLayout()
        Horlayout.add_widget(Verlayout)
        self.add_widget(Horlayout)


class MyApp(App):
    def build(self):
        Screenman = ScreenManager()
        Screenman.add_widget(Mainscre(name="Incio"))
        Screenman.add_widget(Screen_P1(name="check 1"))
        Screenman.add_widget(Screen_P2(name="check 2"))
        Screenman.add_widget(Screen_P3(name="check 3"))
        Screenman.add_widget(Results(name="resultados"))
        return Screenman


app = MyApp()
app.run() 