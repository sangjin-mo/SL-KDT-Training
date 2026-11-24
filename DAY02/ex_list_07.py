# -------------------------------------------------------------
# 순서있는 자료형 Sequence Type - (1) List
# - 얕은 복사 & 깊은 복사
# -------------------------------------------------------------
# 모듈 로딩 : import 모듈이름 단, 확장자 제외
# 깊은 복사 관련 기능 사용
# -------------------------------------------------------------
import copy

# 리스트 객체 생성
ldata1 = [11, -3, 7, [-1, 5]]       
ldata2 = ldata1.copy()
ldata3 = copy.deepcopy(ldata1)
# 주소 확인 
print(f'ldata1 => {id(ldata1)}, ldata2 => {id(ldata2)}, ldata3 => {id(ldata3)}')

# 원소값 변경
ldata1[0] = 'A'
ldata1[-1][-1] = 'F'
print(f'ldata1 => {ldata1}, ldata2 => {ldata2}, ldata3 => {ldata3}')
