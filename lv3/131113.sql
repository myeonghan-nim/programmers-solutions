-- 출고일이 없으면 출고미정, 5월 1일 이하면 출고완료, 그 뒤면 출고대기로 CASE에서 위부터 차례로 판정한다
SELECT ORDER_ID, PRODUCT_ID, DATE_FORMAT(OUT_DATE, '%Y-%m-%d') AS OUT_DATE,
       CASE
           WHEN OUT_DATE IS NULL THEN '출고미정'
           WHEN OUT_DATE <= '2022-05-01' THEN '출고완료'
           ELSE '출고대기'
       END AS 출고여부
FROM FOOD_ORDER
ORDER BY ORDER_ID
