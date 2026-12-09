-- 2021년에 잡은 물고기를 반열린 구간으로 걸러 시각이 붙은 값도 빠짐없이 센다
SELECT COUNT(*) AS FISH_COUNT
FROM FISH_INFO
WHERE TIME >= '2021-01-01' AND TIME < '2022-01-01'
