import random
import main

def start():
    while True:
        bentuk_goa = '|_|'
        goa_kosong = [bentuk_goa] * 4 #goa yang kosong
        zencum_position = random.randint(1, 4)

        goa = goa_kosong.copy() #goa untuk summon si zencum
        goa[zencum_position - 1] = '|0-0|'

        goa_kosong = '  '.join(goa_kosong)
        goa = '  '.join(goa)



        print(f'Sekarang kamu perhatikan goa dibawah ini\n\n{goa_kosong}\n')

        pilihan_user = int(input('menurut kamu di goa mana Zencum berada? [ 1 / 2 / 3 / 4 ] : '))
        print()
        while pilihan_user < 1 or pilihan_user > 4:
                pilihan_user = int(input('Pilihan tidak valid, silahkan coba lagi [ 1 / 2 / 3 / 4 ] : '))
            
        
        if pilihan_user == zencum_position:
            print(f'\n{goa}\n\nSELAMAT KAMU MENANG! Zencum ada di goa {zencum_position}')
        else:
            print(f'\n{goa}\n\nKAMU KALAH! Zencum ada di goa {zencum_position}')

        play_again = input('\n\napakah mau lanjut lagi? [y/n] ')
        if play_again == 'n':
            main.menu()
           
    
if __name__ == '__main__': #pemanggil function / def
    start()