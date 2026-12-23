-- => 실습 계정 edu 만들기
-- => 비밀번호는 큰따옴표 " " 로 감쌈 (작은따옴표 ' ' 는 오류)
CREATE USER edu IDENTIFIED BY "YOUR_PASSWORD";
-- => edu 계정에 실습에 필요한 권한 주기
-- => DB_DEVELOPER_ROLE   : 접속, 테이블 만들기 등 개발에 필요한 권한 묶음
-- => UNLIMITED TABLESPACE : 데이터를 저장할 공간을 제한 없이 사용
GRANT DB_DEVELOPER_ROLE, UNLIMITED TABLESPACE TO edu;
