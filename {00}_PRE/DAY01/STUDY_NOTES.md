<!-- DAY_REVIEW_START -->

# 준비교육 DAY01 — 개발환경과 Python 첫 실행

최종 보완: 2026-11-30. 현재 폴더의 수업 코드와 대화에서 복습한 내용을 기준으로 정리했습니다.

## 학습 목표

Conda 환경과 작업 폴더를 구분하고, 변수에 기본 자료형을 저장해 확인합니다.

## 개념과 코드 따라 하기

### 변수는 객체에 붙인 이름

`=`는 대입입니다. 문자열·정수·실수·논리값은 서로 다른 자료형입니다.

```python
name = '홍길동'
age = 20
average = 91.5
is_student = True
print(f'{name}: {type(name)}')
print(f'{age}: {type(age)}')
print(f'{average}: {type(average)}')
print(f'{is_student}: {type(is_student)}')
```

**실행 결과**

```text
홍길동: <class 'str'>
20: <class 'int'>
91.5: <class 'float'>
True: <class 'bool'>
```

### 참과 거짓

숫자 0과 빈 문자열은 거짓입니다. 문자열 "0"은 글자가 있으므로 참입니다.

```python
print(f'{bool(0)}, {bool(1)}, {bool(-1)}')
print(f'{bool("")}, {bool("0")}')
```

**실행 결과**

```text
False, True, True
False, True
```

## 자주 쓰는 문법 정리

| 항목 | 의미 | 확인 방법 |
|---|---|---|
| Conda 환경 | Python과 패키지 묶음 | `conda env list` |
| 인터프리터 | 코드를 실행하는 Python | `sys.executable` |
| 작업 폴더 | 상대경로를 해석하는 기준 | `os.getcwd()` |
| 패키지 | 추가로 설치하는 기능 | `conda list -n PY311` |

## 실습할 때 주의할 점

사용자가 제공한 기록에서 `PY311` 생성과 Python 3.11.18 실행이 확인되었습니다. 현재 패키지 버전을 다시 검사한 자료는 아닙니다. `check_pkg.py`의 import 목록은 설치 완료 목록이 아닙니다. base에 있는 패키지는 PY311로 자동 복사되지 않습니다.

```powershell
conda env list
conda activate PY311
python --version
python -c "import sys, os; print(sys.executable); print(os.getcwd())"
conda list -n PY311
```

VS Code에서는 `Python: Select Interpreter`에서 PY311을 선택합니다. 기존 디버그 설정의 `"cwd": "${fileDirname}"`는 실행 파일의 폴더를 작업 폴더로 사용하게 합니다. 패키지나 환경을 삭제할 필요는 없습니다.

## 스스로 복습하기

- **질문:** 가상환경과 DAY 폴더는 같은 것인가?
  **확인:** 환경은 실행 도구와 패키지, DAY 폴더는 작성한 파일을 보관하는 위치입니다.
- **질문:** "True"와 True는 같은 자료형인가?
  **확인:** 앞은 str, 뒤는 bool입니다.

## 작성한 코드 찾아보기

- [check_pkg.py](check_pkg.py)
- [ex_python_path.py](ex_python_path.py)
- [hello.py](hello.py)

## 수업 코드 원문

원문에는 학습 중 작성한 오류나 미완성 부분이 있을 수 있습니다. 위 해설의 수정 사항과 비교하며 읽습니다. HW 파일은 포함하지 않습니다.

<details>
<summary>check_pkg.py 원문 펼치기</summary>

```python
# -----------------------------------------
# 개발환경 설치된 패키지 체크
# -----------------------------------------
# 모듈 로딩
import pandas as pd 
import sklearn as sk
import matplotlib as mp
import cv2
import numpy  

# 버전 정보 출력
print(f'pandas      v.{pd.__version__}')
print(f'sklearn     v.{sk.__version__}')
print(f'matplotlib  v.{mp.__version__}')
print(f'opencv      v.{cv2.__version__}')
print(f'numpy       v.{numpy.__version__}')
```

</details>

<details>
<summary>ex_python_path.py 원문 펼치기</summary>

```python
## ---------------------------------------------------------------------
## 경로
## - 절대경로 : [예] C:\Users\kwon\Desktop\PYTORCH_IMAGE\data\flower.jpg
## - 상대경로 : [예] ../data/flower.jpg
## ---------------------------------------------------------------------
## Python 상대경로 설정
## - Run and Debug 패널 메뉴 선택 >> create a launch.json file 클릭
##   -> .vscode/launch.json 파일에 
##      "cwd":"${fileDirname}" 추가

## - Manage 패널 메뉴 선택 >> Settings 항목 클릭
##   -> 검색어 입력 창에 python terminal 입력
##   -> Python > Terminal: Execute In File Dir 메뉴 체크

## ------------------------------------------------------------------
## 실행 및 체크
## (1) 오른쪽 상단 ▷ 메뉴 클릭
## (2) 왼쪽 상단 Run > Run withot Debugging Ctrl+F5
## ------------------------------------------------------------------
import os
print("현재 작업 디렉터리:", os.getcwd())
```

</details>

<details>
<summary>hello.py 원문 펼치기</summary>

```python
# 설명 : 파이썬 변수 선언
# 문법 : 변수명 = 데이터
#    힙 영역에 저장된 데이터의 주소를 저장하는 변수
#-------------------------------------------------
# 변수 언언 및 초기화    
name = "홍길동"   # 글자 데이터 => " ", ' '
gender = "F"     # '홍길동', 'F'
message = """Good 
luck"""          # 여러줄 문자열

# 숫자 데이터 변수
age = 10
avg = 9.9

# 논리 데이터 변수 : 0 is False, 1 is True
is_ok = True    # 'True'는 문자열
```

</details>

<!-- DAY_REVIEW_END -->
