# ------------------------------------------------------------------
# 집합 자료형 - Set
# - 특징 : 중복 데이터 저장하지 않음
#       : index, Key 없음, 순서도 없음
# - 문법 : 변수명 = {1, True, "Good"}
#         변수명 = {}    <- 빈 dict
#               = set() <- 빈 set     
# ------------------------------------------------------------------
# set 전용 메서드
# ------------------------------------------------------------------

## => 원소 추가 메서드 : add(데이터)
sdata = set()

sdata.add(10)
sdata.add(7)
sdata.add(7)
sdata.add(2)
sdata.add(7)
print(f'sdata : {sdata}')

## => 한번에 여러가 추가 : update(데이터)
sdata.update([11,7,9,11,7,7])
print(f'sdata : {sdata}')

## => 원소 삭제 : remove(data)
sdata.remove(11)
print(f'sdata : {sdata}')
# sdata.remove(5) -> Error
# sdata.discard(5) -> ok

# pop -> 앞에 순서대로 
print(sdata.pop()) # 2
print(sdata.pop()) # 7
print(sdata.pop()) # 9