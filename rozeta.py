from turtle import rt, lt, fd, bk, pencolor, speed, pensize
from turtle import fillcolor, begin_fill, end_fill

speed('fastest')

pensize(3) 

def kwadrat(bok, kolor):
    fillcolor(kolor)
    begin_fill()
    for i in range(4):
        fd(bok)
        rt(90)
    end_fill()    
        
def rozeta(N, a, b):
    for i in range(N):
        pencolor('blue')
        fd(a)
        kwadrat(b, 'magenta')
        
        bk(a)
        rt(360/N)
                
rozeta(7, 100, 60)


input('Koniec')