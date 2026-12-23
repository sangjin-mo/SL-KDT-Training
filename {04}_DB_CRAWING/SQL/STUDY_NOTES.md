# DAY01 복습 · Oracle 설치와 접속

학습일: 2026-12-23. [강의자료](MATERIALS/DAY01_Oracle%20설치와%20접속%20확인.pdf)와 실제 확인·작성한 SQL을 구분했다.

## 1. 서버와 클라이언트

- Oracle Database: 데이터를 보관하고 SQL 요청을 처리하는 서버.
- SQL Plus: 명령행 접속 도구.
- Oracle SQL Developer for VSCode: VS Code 안에서 접속·SQL 실행을 제공하는 확장. 별도 데스크톱 프로그램의 아이콘과 구분한다.
- oracledb: Python 코드에서 Oracle에 접속하는 패키지. VS Code 확장과 다른 구성요소다.

## 2. 오늘 실제 확인한 상태

- Oracle AI Database 26ai Free 설치 확인.
- `OracleServiceFREE`, TNSListener 서비스 실행 확인.
- SQL Plus에서 `FREE` 인스턴스 OPEN, `FREEPDB1` READ WRITE 확인.
- 리스너 포트 1521 및 READY 상태 확인.
- 오전 확장 설치가 지연됐을 때 VS Code 로그에서 `oracle.sql-developer`의 Failed to fetch와 다운로드 임시 파일 0바이트를 확인했다. 이는 DB 설치 실패와 다른 문제다.
- 이번 복습 업로드에서는 확장 최종 설치·edu 로그인 성공을 다시 확인하지 않았다. 이미 확인한 DB 상태와 미확인한 접속 상태를 구분한다.

## 3. 접속 항목 의미

| 항목 | 의미 | 교안의 실습 값 |
|---|---|---|
| Host | 접속할 서버 | localhost: 내 컴퓨터 |
| Port | 접속 포트 | 1521 |
| Service Name | 접속할 DB 서비스 | FREEPDB1 |
| Username | 계정 | system 설정용 / edu 실습용 |
| Password | 계정 비밀번호 | 공개 기록에 실제 값 기재하지 않음 |

`FREE`는 컨테이너 DB, `FREEPDB1`은 실습용 플러그형 DB다. 강의 계정과 테이블은 FREEPDB1에 만드는 흐름이다.

## 4. 작성한 계정 생성 SQL

```sql
-- FREEPDB1에 접속한 관리자 계정에서 실행하는 실습 예시
CREATE USER edu IDENTIFIED BY "YOUR_PASSWORD";
GRANT DB_DEVELOPER_ROLE, UNLIMITED TABLESPACE TO edu;
```

- `CREATE USER`: 계정 생성. 비밀번호 자리에 실제 사용할 값을 지정한다.
- `GRANT`: 권한 부여.
- `DB_DEVELOPER_ROLE`: 해당 Oracle 버전의 개발용 권한 묶음.
- `UNLIMITED TABLESPACE`: 저장 공간 quota 제한을 없애는 시스템 권한. 실제 디스크가 무한해진다는 뜻은 아니다.
- 큰따옴표는 SQL의 구분 식별자에 쓰며, 비밀번호를 작은따옴표 문자열처럼 작성하지 않는다. 교안 방식대로 큰따옴표를 사용했다.
- 로컬 add_user.sql은 그대로 두고 GitHub 공개용 사본의 비밀번호만 YOUR_PASSWORD로 치환했다.
- 위 CREATE/GRANT는 복습 검증 중 실행하지 않았다. 이미 있는 계정에 CREATE USER를 다시 실행하면 오류가 날 수 있다.

## 5. 접속 확인용 읽기 SQL — 교안 27~29쪽

```sql
SELECT user FROM dual;
SELECT 10 * 3 FROM dual;
SELECT 'SL' || ' 부트캠프' FROM dual;
```

예상 결과는 edu 접속 시 `EDU`, 계산 `30`, 연결 문자열 `SL 부트캠프`다. 이는 교안의 기대 결과이며 이번 업로드에서 edu 계정으로 재실행해 얻은 결과는 아니다.

- `dual`: Oracle에서 표현식 결과 등을 조회할 때 쓰는 한 행의 테이블.
- `||`: 문자열 연결.
- `;`: SQL 문장 구분.
- VS Code 교안 기준 Ctrl+Enter는 현재 문장, F5는 스크립트 실행.

## 6. 사실 → 의미 → 다음 확인

- **사실:** 서버·리스너·FREEPDB1은 동작하는 것을 확인했고, edu 생성·권한 부여 SQL을 작성했다.
- **의미:** DB 서버 설치와 개발 도구 확장 설치, 계정 생성, 실제 로그인을 각각 구분해야 한다.
- **다음 확인:** SQL Developer 확장 완료 → FREEPDB1의 edu로 접속 → 위 읽기 SQL 세 개 실행 → Python oracledb 연결 확인.
