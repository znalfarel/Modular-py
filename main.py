from libs import welcome_message, exit_program
from games import zencum
from tools import warung

def menu():
    user_option = int(input(f'Menu program:\n1. Zencum Games\n2. Warung Apps\n3. Exit\n\nSilahkan pilih : '))
    if user_option == 1:
        zencum.start()
    elif user_option == 2:
        warung.start()
    elif user_option == 3:
        exit_program()
    else:
        print('Hanya boleh pilih pilihan yang tersedia di menu!')
    

def main():
    welcome_message()
    menu()

if __name__ == '__main__': #pemanggil function / def
    main()