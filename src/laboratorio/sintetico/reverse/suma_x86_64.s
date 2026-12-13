.text
.globl sum_two
sum_two:
    leal (%rdi,%rsi), %eax
    ret
