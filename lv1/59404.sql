-- 이름 순으로 정렬하고, 이름이 같으면 보호 시작일이 늦은 동물이 먼저 오게 한다
SELECT ANIMAL_ID, NAME, DATETIME
FROM ANIMAL_INS
ORDER BY NAME, DATETIME DESC
