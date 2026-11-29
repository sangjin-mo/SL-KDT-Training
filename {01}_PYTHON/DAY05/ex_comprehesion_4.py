## ------------------------------------------------------------------
## comprehension
## - list / tuple / dict / set + comprehension
## - list / tuple / dict / set + for + 조건부표현식
## - [for ~ in     if]
## ------------------------------------------------------------------
## 입력받은 str 타입 숫자를 저장한 리스트 -> int 형변환 다시저장
## ------------------------------------------------------------------
## - sol(1)

# data = '1,2,3,4,5,6,7,8,9'

# ## str -> int 형변환
# dataList = data.split(',')
# print(f'[str] {dataList}')
# for data in dataList:
#     data = int(data)
# print(f'[int] {dataList}')    

# ## => 원소 인덱스에 형변환 결과 저장
# ## => enumerate() : 원소 인덱스, 원소를 주는 반복자
# for idx, data in enumerate(dataList):
#     dataList[idx] = int(data)
# print(f'[int] {dataList}') 

## => List Comprehension
data = '1,2,3,4,5,6,7,8,9'
dataList = data.split(',')
dataList = [ int(data)for data in dataList]
print(f'[int] {dataList}')