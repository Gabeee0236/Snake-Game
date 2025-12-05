# I followed along with a tutorial to create a simple snake game using Python and the Pygame library. Link: https://www.youtube.com/watch?v=FtqWCo1_I4g
import tkinter
import random   
# tkinter is GUI toolkit. Usefull for creating simple games and applications. Without installling anything extra, it comes pre-installed with Python.

ROWS = 25
COLS = 25
TITLE_SIZE = 25

WINDOW_WIDTH = TITLE_SIZE * ROWS
WINDOW_HEIGHT = TITLE_SIZE * COLS

class Tile:
    def __init__(self,x,y):
        self.x = x
        self.y = y
#resaon for using class tile is to create multiple tiles easily without rewriting code. Whhich where the snake will move on. definitioin of class: a blueprint for creating objects. An object has properties and methods(functions) associated with it.


#game window
window = tkinter.Tk()
window.title("Snake Game")
window.resizable(False, False)
#window.resizable(width=False, height=False) #prevents the user from resizing the window

canvas = tkinter.Canvas(window, bg = "black", width = WINDOW_WIDTH, height = WINDOW_HEIGHT, borderwidth = 0, highlightthickness = 0)
canvas.pack()
window.update()
#we did this to remove the border on the window. canvas.pack allows arrange a canvas in the window.

#this is to center the window
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))
#format "(width) x (height) + (x) + (y)"
#int definition: a whole number, positive or negative, without decimals, of unlimited length.
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")
#an f stiring is a string that is prefixed with 'f' or 'F'. It allows expressions to be embedded inside string literals, using curly braces {}.
#the resason we use f strings is to make it easier to read and write the code.

#initialzing game
snake = Tile(5*TITLE_SIZE, 5*TITLE_SIZE) #single tile for snakes head. Spawn of the snake.
food = Tile(10*TITLE_SIZE, 10*TITLE_SIZE) #single tile for food. Spawn of the food.
snake_body = [] #multple snake tiles for the body of the snake.
velocityX = 0 #initial velocity of snake in x direction
velocityY = 0 #initial velocity of snake in y direction
game_over = False #game over flag
score = 0 #initial score
bomb = Tile(random.randint(0, COLS-1) * TITLE_SIZE, random.randint(0, ROWS-1) * TITLE_SIZE) #random spawn for bomb

def change_direction(e): #e = event. This gives definition to KeyRelease event on line 67.
    #print(e) #prints the event object
    #print(e.keysym) #keysym is the key that was pressed
    global velocityX, velocityY, game_over #global variables are variables that are defined outside of a function and can be accessed inside the function.
    if (game_over): 
        return #will stop the function from running if game over is true.
    

    if (e.keysym == "Up" and velocityY != 1):
        velocityX = 0
        velocityY = -1
    elif (e.keysym == "Down" and velocityY != -1):
        velocityX = 0
        velocityY = 1
    elif (e.keysym == "Left" and velocityX != 1):
        velocityX = -1
        velocityY = 0
    elif (e.keysym == "Right" and velocityX != -1):
        velocityX = 1
        velocityY = 0
        #all of these are to change the direction of the snake based on the key pressed. goes based of the x and y axis.
        #definition of elif: else if. It is used to check multiple expressions for TRUE and execute a block of code as soon as one of the conditions evaluates to TRUE.
        #we add the and velocity checks to prevent the snake from going back on itself.

def move():
    global snake, food, snake_body, game_over, score, bomb
    if (game_over):
        return #will stop the function from running if game over is true.   
    
    if (snake.x < 0 or snake.x >= WINDOW_WIDTH or snake.y < 0 or snake.y >= WINDOW_HEIGHT): #check for wall collision
        game_over = True
        print("Game Over! You hit the wall.")
        return
    
    for tile in snake_body: #check for self collision
        if (snake.x == tile.x and snake.y == tile.y):
            game_over = True
            print("Game Over! You ran into yourself.")
            return

    #collision
    if (snake.x == food.x and snake.y == food.y):
        snake_body.append(Tile(food.x, food.y)) #adds a new tile to the snake body at the current position of the snake head. Definition of append: add an item to the end of the list.
        food.x = random.randint(0, COLS-1) * TITLE_SIZE
        food.y = random.randint(0, ROWS-1) * TITLE_SIZE #this is to respawn the food at a random position on the grid after the snake eats it.
        score += 1

    #update snake body
    for i in range(len(snake_body)-1, -1,-1): #len definition: returns the number of items in an object. Here it returns the number of tiles in the snake body list.
        tile = snake_body[i]
        if i == 0:
            tile.x = snake.x
            tile.y = snake.y
        else:
            prev_tile = snake_body[i-1] #prev tile is the tile before the current tile in the list.
            tile.x = prev_tile.x
            tile.y = prev_tile.y
    #we did this to make the snake body follow the head of the snake. Since it would previously just stay in one place and spawn body tiles randomly acroos the screen.


    snake.x += velocityX * TITLE_SIZE
    snake.y += velocityY * TITLE_SIZE #we did this to move the snake based on the velocity.


def draw():
    global snake, food, snake_body, game_over, score, bomb
    move()

    canvas.delete("all") #clears the canvas before redrawing everything

    #draw food
    canvas.create_rectangle(food.x, food.y, food.x + TITLE_SIZE, food.y + TITLE_SIZE, fill = "red")

    #draw snake
    canvas.create_rectangle(snake.x, snake.y, snake.x + TITLE_SIZE, snake.y + TITLE_SIZE,fill = "lime green")

    for tile in snake_body: #creates each tile in the snake body
        canvas.create_rectangle(tile.x, tile.y, tile.x + TITLE_SIZE, tile.y + TITLE_SIZE, fill = "lime green")  #will draw each tile in the snake body list.

    canvas.delete("all") #clears the canvas before redrawing everything

    if (game_over): #creates game over text with final score
        canvas.create_text(WINDOW_WIDTH/2, WINDOW_HEIGHT/2 - 25, font = "Arial 30 bold", text = "Fatality!", fill = "red")
        canvas.create_text(WINDOW_WIDTH/2, WINDOW_HEIGHT/2 + 25, font = "Arial 20", text = f"Final Score: {score}", fill = "white")
        canvas.create_text(WINDOW_WIDTH/2, WINDOW_HEIGHT/2 + 60, font = "Arial 15", text = "Press 'Spacebar' to Restart", fill = "white")  

    else: #else, will draw the score at the top left corner of the screen if the game is not over.
        canvas.create_text(30, 20, font = "Arial 10", text = f"Score: {score}", fill = "white")

    
    window.after(100, draw) #calls the draw function every 100 milliseconds. 10 frames per second. Definition of after: calls a function after a given time.

 
draw() #the reason we have the draw here is to start the game loop. It will call itself every 100 milliseconds because of the window.after line in the

window.bind("<KeyRelease>", change_direction)
window.mainloop()
#makes sure the windows always stays open
