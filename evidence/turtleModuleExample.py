'''
  * Class: 44-141 Computer Programming I
  * Author: Darek Mason
  * Description: Example of program using the turtle module
  * Due: 1/24/2025
  * I pledge that I have completed the programming assignment independently.
  * I have not copied the code from a student or any source.
  * I have not given my code to any other student and will not share this code with anyone under any circumstances.
'''
#Import statement needed to use the turtle module
import turtle

#Example using different methods available to use with a turtle object
#Draw a rectangle
turtle.forward(50) #move the turtle forward 50 pixels
turtle.left(90)    #turn the turtle 90 degrees to the left
turtle.forward(75)
turtle.left(90)
turtle.forward(50)
turtle.left(90)
turtle.forward(75)

#Draw a circle and move the turtle to a different spot in the window
turtle.penup() #Lift pen so no line is being drawn
turtle.goto(-100, 100) #move the turtle to a specific pixel location on x,y axis
turtle.pendown() #put pen down so that turtle draws a line
turtle.circle(50) #draw a circle with a radious 50

turtle.done()