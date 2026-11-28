
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.graphics import Color, Ellipse, Rectangle
from random import randint

class Game(Widget):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.bird = 0
        self.v = 0
        self.pipes = []
        self.score = 0
        self.state = "start"
        self.lbl = Label(font_size=32, color=(1,1,1,1))
        self.add_widget(self.lbl)
        Clock.schedule_interval(self.update, 1/60)

    def start(self):
        self.bird = self.height*0.5
        self.v = 0
        self.pipes = []
        self.score = 0
        self.state = "play"
        self.spawn()

    def spawn(self):
        c = randint(int(self.height*0.4), int(self.height*0.7))
        self.pipes.append([self.width, c, False])

    def on_touch_down(self, touch):
        if self.state != "play":
            self.start()
        self.v = self.height*0.012
        return True

    def update(self, dt):
        if self.state == "play":
            self.v -= self.height*0.0007
            self.bird += self.v

            pw = self.width*0.12
            bx = self.width*0.22
            gap = self.height*0.30

            if not self.pipes or self.pipes[-1][0] < self.width*0.65:
                self.spawn()

            for p in self.pipes:
                p[0] -= self.width*0.004

                if p[0]+pw < bx and not p[2]:
                    p[2] = True
                    self.score += 1

                if bx+65 > p[0] and bx < p[0]+pw:
                    if self.bird < p[1]-gap/2 or self.bird+65 > p[1]+gap/2:
                        self.state = "over"

            self.pipes = [p for p in self.pipes if p[0]>-pw]

            if self.bird < 45 or self.bird+65 > self.height:
                self.state = "over"

        self.draw()

    def draw(self):
        self.canvas.clear()
        pw = self.width*0.12
        gap = self.height*0.30
        bx = self.width*0.22

        with self.canvas:
            Color(0.35,0.78,0.85)
            Rectangle(pos=(0,0), size=self.size)

            # ابرها
            Color(0.92,0.97,1)
            for x,y in [(self.width*.15,self.height*.75),
                         (self.width*.72,self.height*.85),
                         (self.width*.45,self.height*.55)]:
                Ellipse(pos=(x,y), size=(75,40))
                Ellipse(pos=(x+20,y+15), size=(60,50))
                Ellipse(pos=(x+45,y), size=(65,40))

            # لوله‌ها
            for x,c,_ in self.pipes:
                Color(0.25,0.65,0.15)
                Rectangle(pos=(x,40), size=(pw,c-gap/2-40))
                Rectangle(pos=(x,c+gap/2), size=(pw,self.height-c-gap/2))
                Rectangle(pos=(x-5,c-gap/2-15), size=(pw+10,15))
                Rectangle(pos=(x-5,c+gap/2), size=(pw+10,15))

            # پرنده بزرگ
            Color(1,0.8,0.2)
            Ellipse(pos=(bx,self.bird), size=(65,65))
            Color(1,0.6,0)
            Ellipse(pos=(bx+10,self.bird+10), size=(30,35))
            Color(1,1,1)
            Ellipse(pos=(bx+42,self.bird+38), size=(16,16))
            Color(0,0,0)
            Ellipse(pos=(bx+48,self.bird+43), size=(7,7))

            # زمین
            Color(0.35,0.75,0.2)
            Rectangle(pos=(0,0), size=(self.width,40))

        if self.state == "play":
            self.lbl.text = str(self.score)
            self.lbl.center = (self.width/2,self.height*0.85)
        elif self.state == "start":
            self.lbl.text = "TAP TO START"
            self.lbl.center = (self.width/2,self.height/2)
        else:
            self.lbl.text = f"GAME OVER\nScore: {self.score}\nTap to restart"
            self.lbl.center = (self.width/2,self.height/2)

class MyApp(App):
    def build(self):
        return Game()

MyApp().run()
