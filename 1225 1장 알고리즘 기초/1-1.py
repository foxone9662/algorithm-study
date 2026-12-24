#1C-1


print('이름을 입력하세요: ',end='')
name=input()
print(f"환영합니다 {name}님")


#1-2

def max3(a,b,c):
    max=a
    if b>max: max=b
    if c>max: max=c

    return max

print(f'max3(3,2,1)= {max(3,2,1)}')
print(f'max3(3,2,2)= {max(3,2,2)}')

print(f'max3(3,1,2)= {max(3,1,2)}')

print(f'max3(3,2,3)= {max(3,2,3)}')

#1C-2

def med3(a,b,c):
    if a>=b:
        if b>=c:
            return c
        elif a<=c:
            return a
        else:
            return c
    elif a>c:
        return a
    elif b>c:
        return c
    else:
        return b


print('중앙값 구하기')
a=int(input("정수 a의 값을 입력하세요: "))
b=int(input("정수 b의 값을 입력하세요: "))
c=int(input("정수 c의 값을 입력하세요: "))

print(f"중앙값은 {med3(a,b,c)}")

