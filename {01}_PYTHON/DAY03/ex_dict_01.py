# ------------------------------------------------------------------
# 맵핑 자료형 - Dict
# - 특징 : 
# - 문법 : 
# ------------------------------------------------------------------
# 5과목 중간고사 점수를 input으로 입력을 받아 jumsu 변수에 저장

# (1) 5과목 점수 저장용 리스트 변수 선언 사용자로부터 점수 입력 받기
jumsu = []


# (2) 입력 받은 점수 jumsu에 저장
# score 형변환 str => int
score = input("점수 입력: ")
jumsu.append(int(score))

score = input("점수 입력: ")
jumsu.append(int(score))

score = input("점수 입력: ")
jumsu.append(int(score))

score = input("점수 입력: ")
jumsu.append(int(score))

score = input("점수 입력: ")
jumsu.append(int(score))

# (3) 저장된 점수 출력 & 합계 & 평균 
# sum() , sum()/len()
print(f'jumsu : {jumsu}, sum : {sum(jumsu)}, avg : {sum(jumsu)/len(jumsu)}')

# ------------------------------------------------------------------------------
# DICT
jumsuDict = {'국어': 98, '체육': 100, '과학': 81}    # 키 : 값