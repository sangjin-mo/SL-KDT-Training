# ------------------------------------------------------------------
# 집합 자료형 - Set
# - 특징 : 중복 데이터 저장하지 않음
#       : index, Key 없음, 순서도 없음
# - 문법 : 변수명 = {1, True, "Good"}
#         변수명 = {}    <- 빈 dict
#               = set() <- 빈 set     
# ------------------------------------------------------------------
# set 인스턴스 생성
data = set()
print(f'data type: {type(data)}, 원소 개수: {len(data)}개, 데이터 : {data}')

# 중복 값이 있으면 자체적으로 중복 제거함
data = {1, 4, 1, 5, "Good", 2, False, 1}
print(f'data type: {type(data)}, 원소 개수: {len(data)}개, 데이터 : {data}')

# 중복값, 변경 가능 원소 허용 안함
# set 안에 값은 변경 할 수 없는 값만 가능함 list x -> tuple o
# data = {1, 4, 1, 5, [11, 44]} ->  unhashable type: 'list'
data = {1, 4, 1.0, 5, (11, 44)}
print(f'data type: {type(data)}, 원소 개수: {len(data)}개, 데이터 : {data}')