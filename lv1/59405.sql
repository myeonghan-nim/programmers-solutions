-- 보호 시작일 순으로 정렬한 뒤 첫 행만 남기면 가장 먼저 들어온 동물이다
SELECT NAME
FROM ANIMAL_INS
ORDER BY DATETIME
LIMIT 1
