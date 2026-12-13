.text
.globl classify_demo
.type classify_demo, @function
classify_demo:
    test %rdi, %rdi
    jl .negative
    je .zero
    mov $1, %eax
    ret
.zero:
    xor %eax, %eax
    ret
.negative:
    mov $-1, %eax
    ret
