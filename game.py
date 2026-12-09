import random
import time

from draw import draw_d20, draw_d6, draw_d4

def print_dramatic_text(text: str, delay=0.1):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

if __name__ == '__main__':
    # create character by collecting user input (name + class)
    # print character sheet
    # specify roll that must be beat and enemy initiative by collecting user input
    # any buffs / debuffs?
    # any critical success / failure?

    name = input('Name: ')

    print_dramatic_text('Your name is ' + name + ' ... good luck crossing the road!')

    player_steps = 0
    lives = 3

    input('Press Enter to roll a d6.')
    roll = random.randint(1, 6)
    draw_d6(roll)

    player_steps += roll

    if roll == 1 or roll == 2:
        print_dramatic_text('You only move ' + str(roll) + ' steps ... yikes!')
        lives -= 1
        print_dramatic_text('You now have two lives..')
    elif roll == 3 or roll == 4:
        print_dramatic_text('You move ' + str(roll) + ' steps ... yay!')
    else:
        print_dramatic_text('Wow! You moved ' + str(roll) + ' steps!')

    player_steps = 0
    

    input('Press Enter to roll a d6.')
    roll = random.randint(1, 6)
    draw_d6(roll)

    player_steps += roll
    

    if roll == 1 or roll== 2: 
        lives -=1
        print_dramatic_text ('There is now heavy traffic incoming!')
        print_dramatic_text ('You now have one life ... be careful!')
    elif roll == 3 or roll == 4 :
        print_dramatic_text ('There is light traffic be careful!')
    else : 
        print_dramatic_text ('You have a clear street, roll to cross again!')

    print_dramatic_text ('The last round is coming up, good luck making it across the road!')

    input('Press Enter to roll a d6.')
    roll = random.randint(1, 6)
    draw_d6(roll)

    player_steps += roll
    
    if roll == 1 or roll == 2: 
        lives -=1
        print_dramatic_text (' GAME OVER, YOU DIED :( ')
    elif roll == 3 or roll == 4 :
        print_dramatic_text ('You surived, but barely..')
    else: 
        print_dramatic_text ('YOU WON!')

    


