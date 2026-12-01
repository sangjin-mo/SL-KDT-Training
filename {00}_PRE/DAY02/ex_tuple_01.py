# -------------------------------------------------------------
# 순서있는 자료형 Sequence Type - (2) Tuple
# - 특징 : 저장 후 변경(추가 수정 삭제) 불가함
# - 사용 : 변경하면 안 되는 데이터 저장 시 사용
# - count, index 메서드만 사용 가능
# - 변경되면 안 되는 데이터
# -------------------------------------------------------------
# tuple 객체 사용
# - 형식 : 변수명 = (데이터1, 데이터2, 데이터3)
#         변수명 = 데이터1, 데이터2, 데이터3
#         변수명 = (데이터1,)
#         변수명 = 데이터1,
# => 지역 번호, 지역명 저장
local = ('053', '대구')
local = '053', '대구'
gender1 = '남',
gender2 = '남'
print(f'local => {type(local)}, {len(local)}개, {local}')
print(f'gender1 => {type(gender1)}, {len(gender1)}개, {gender1}')
print(f'gender2 => {type(gender2)}, {len(gender2)}개, {gender2}')

# => 원소 읽기 : 변수명[인덱스] => 시작:끝:간격
print(f'local => {local[0]},{local[-1]}')
print(f'local => {local[0:1]}')

# => 순서있는 데이터 타입의 공통 특징 : 연산자(+, *, in, not in)
print(local + local) # tuple
print(local*3)
print('053' in local, '0' in local)

# => 변경 : 추가/삭제/수정 => 불가
# local[0] = 100 / del local[0] => Error

# => List 형변환 후 처리 => tuple로 형변환 
# 대구 => 최강대구
local = list(local)
local[-1] = '최강대구'

local = tuple(local)
print(local)