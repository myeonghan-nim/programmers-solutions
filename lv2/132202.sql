-- 2022년 5월 예약만 남겨 진료과별로 묶어 건수를 세고, 건수가 같으면 진료과 코드 순으로 정렬한다
SELECT MCDP_CD AS '진료과코드', COUNT(*) AS '5월예약건수'
FROM APPOINTMENT
WHERE DATE_FORMAT(APNT_YMD, '%Y-%m') = '2022-05'
GROUP BY MCDP_CD
ORDER BY COUNT(*) ASC, MCDP_CD ASC
