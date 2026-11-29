# ------------------------------------------------------------------
# 순서있는 자료형 - (4) range
# - 특징 : 연속 되거나 일정한 규칙이 있는 정수를 범위로 표현하는 타입
# - 문법 : range(시작숫자, 끝숫자 + 1, 간격)
# ------------------------------------------------------------------
# 1 ~ 50 까지 정수를 data라는 변수에 저장
# data = [1,2,3,....,50] -> x
numObj = range(1, 51)

print(f'numObj type : {type(numObj)}, data : {numObj}')
print(f'numObj range => list type : {type(list(numObj))}, data : {list(numObj)}')

# 2의 배수만 저장
twoObj = range(2, 51, 2)

print(f'twoObj type : {type(twoObj)}, data : {twoObj}')
print(f'twoObj range => tuple type : {type(tuple(twoObj))}, data : {tuple(twoObj)}')