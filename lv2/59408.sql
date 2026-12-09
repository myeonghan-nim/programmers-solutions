-- COUNT(DISTINCT)는 NULL을 세지 않고 중복을 한 번만 세므로 그대로 이름 종류 수가 된다
SELECT COUNT(DISTINCT NAME) AS count
FROM ANIMAL_INS
