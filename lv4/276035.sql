-- Front End 스킬 코드를 모두 더해 비트 마스크를 만들고, 개발자의 SKILL_CODE와 AND한 값이 0이 아니면 Front End 스킬을 하나라도 가진 것이다
SELECT ID, EMAIL, FIRST_NAME, LAST_NAME
FROM DEVELOPERS
WHERE (SKILL_CODE & (SELECT SUM(CODE) FROM SKILLCODES WHERE CATEGORY = 'Front End')) > 0
ORDER BY ID
