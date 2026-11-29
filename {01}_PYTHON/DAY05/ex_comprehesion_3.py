## ------------------------------------------------------------------
## comprehension
## - list / tuple / dict / set + comprehension
## - list / tuple / dict / set + for + 조건부표현식
## - [for ~ in     if]
## ------------------------------------------------------------------
## 리스트 A 원소를 리스트 B에 넣어주세요
## 리스트 A 원소값 짝수면 3배/ 홀수면 그대로 넣어주세요
## ------------------------------------------------------------------
## - sol(1)
a = [1, 2, 3, 5, 8, 11]
b = []

for num in a:
    if not num%2:
        b.append(num * 3)
    else:
        b.append(num)

    b.append(num if num%2 else num * 3)

print(f'a => {a}\nb => {b}')    

## - sol(2)
c = [ num  if num%2 else num * 3    for num in a]
#               --(1)--
#                                     --(2)--
#    --(3)--    <---------------       True
print(f'a => {a}\nb => {b}\nc => {c}')    