import turtle

PIXEL_SIZE = 20 
START_X = -150
START_Y = 150

INDENTS = [5, 4, 3, 3, 3, 3, 2, 1, 3, 4, 3]

def setup_turtle():
    """Настройка начальных параметров Turtle и экрана."""
    screen = turtle.Screen()
    screen.setup(width=700, height=600) 
    screen.title("Pixel Art с финальными отступами и заполнением")
    screen.bgcolor("lightblue")
    
    t = turtle.Turtle()
    t.speed(0)  
    t.hideturtle()
    t.pensize(1) 
    return t

def move_to_start(t, row_index):
    """Перемещает черепаху в начальную позицию для новой строки."""
    new_y = START_Y - PIXEL_SIZE * row_index
    t.penup()
    t.goto(START_X, new_y)

def draw_filled_square(t, color):
    """
    РИСУЕТ ЗАПОЛНЕННЫЙ КВАДРАТ ИСХОДНОГО ЦВЕТА.
    Изменено по сравнению с draw_square_outline.
    """
    t.pencolor('black')
    t.fillcolor(color) 
    t.pendown()
    t.begin_fill()
    for _ in range(4):
        t.forward(PIXEL_SIZE)
        t.right(90)
    t.end_fill()
    t.penup()
    t.forward(PIXEL_SIZE)

def draw_row(t, row_data, indent_count):
    """Рисует одну строку пикселей с заданным отступом."""
    
    t.penup()
    t.forward(PIXEL_SIZE * indent_count)
    
    for count, color in row_data:
        for _ in range(count):
            draw_filled_square(t, color)

def main():
    t = setup_turtle()

    row1_data = [(5, 'black')] 

    row2_data = [(7, 'black')]

    row3_data = [(2, 'black'), (5, 'white'), (2, 'black')] 

    row4_data = [(1, 'black'), (7, 'white'), (1, 'black')]

    row5_data = [(1, 'black'), (1, 'white'), (1, 'black'),(1, 'white'), (1, 'orange'),(1, 'white'),  (1, 'black'), (1, 'white'),(1, 'black')] 

    row6_data = [(1, 'black'), (1, 'pink'), (1, 'white'), (3, 'orange'), (1, 'white'), (1, 'pink'), (1, 'black')]
    
    row7_data = [(2, 'black'), (7, 'white'), (2, 'black')]

    row8_data = [(3, 'black'), (7, 'white'), (3, 'black')]

    row9_data = [(1, 'black'), (7, 'white'), (1, 'black')]
    
    row10_data = [(1, 'black'), (5, 'white'), (1, 'black')]
    
    row11_data = [(2, 'orange'), (5, 'black'), (2, 'orange')]

    all_rows = [
        row1_data, row2_data, row3_data, row4_data, row5_data, 
        row6_data, row7_data, row8_data, row9_data, row10_data, row11_data
    ]

    for i in range(len(all_rows)):
        move_to_start(t, i)
        
        draw_row(t, all_rows[i], INDENTS[i])

    turtle.done()

if __name__ == "__main__":
    main()