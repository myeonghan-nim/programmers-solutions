-- 이름에 'el'이 대소문자 구분 없이 들어간 개를 찾으므로 이름을 대문자로 바꾼 뒤 '%EL%'과 비교한다
SELECT ANIMAL_ID, NAME
FROM ANIMAL_INS
WHERE ANIMAL_TYPE = 'Dog'
  AND UPPER(NAME) LIKE '%EL%'
ORDER BY NAME, ANIMAL_ID
