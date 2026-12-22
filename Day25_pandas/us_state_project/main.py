import turtle

import pandas
import pandas as pd

answer_list = []
screen = turtle.Screen()
screen.title('U.S States Game')
screen.setup(width=725, height=491)
image = 'blank_states_img.gif'
screen.addshape(image)
turtle.shape(image)
writer = turtle.Turtle()
writer.hideturtle()
writer.penup()
df = pd.read_csv('50_states.csv', index_col='state')
all_states = df.index.to_list()
right = 0
while len(answer_list) < 50:
    answer_state = screen.textinput(title=f'Guess the State {right}/50',prompt="What's another state name?").title()
    if answer_state == 'Exit':
        missing_states = []
        for state in all_states:
            if state not  in answer_state:
                missing_states.append(state)
        new_data = pandas.DataFrame(missing_states)
        new_data.to_csv('states_to_learn.csv')
        break
    if answer_state in all_states:
        x_coordinates = df.loc[answer_state,'x']
        y_coordinates = df.loc[answer_state,'y']
        writer.goto(x=x_coordinates,y=y_coordinates)
        right +=1
        writer.write(arg=f'{answer_state}')
        answer_list.append(answer_state)

