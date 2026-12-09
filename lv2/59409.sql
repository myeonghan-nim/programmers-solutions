-- 중성화된 동물은 성별 문자열에 Neutered나 Spayed가 들어 있으므로 정규식으로 둘 중 하나가 있는지 본다
SELECT ANIMAL_ID, NAME, IF(SEX_UPON_INTAKE REGEXP 'Neutered|Spayed', 'O', 'X') AS '중성화'
FROM ANIMAL_INS
ORDER BY ANIMAL_ID
