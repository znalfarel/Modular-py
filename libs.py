import socket #mengimport nama pc kita
from time import sleep

PC_NAME = socket.gethostname()

def welcome_message():
    style = '*' * (len(PC_NAME) + 6)
    print(style)
    print(f'** {PC_NAME} **')
    print(style)
    
def exit_program():
    print("Program akan dihentikan dalam")
    sleep(1)
    print('3')
    sleep(1)
    print('2')
    sleep(1)
    print('1')
    sleep(1)
    print('Program berhenti')
    exit()

if __name__ == '__main__': #pemanggil function / def
    welcome_message()
    exit_program()