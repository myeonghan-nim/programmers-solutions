-- 형질은 비트로 저장되어 있으므로 2번 형질 비트(2)가 꺼져 있고, 1번이나 3번 형질 비트(1과 4의 합 5) 중 하나가 켜진 개체를 센다
SELECT COUNT(*) AS COUNT
FROM ECOLI_DATA
WHERE (GENOTYPE & 2) = 0
  AND (GENOTYPE & 5) > 0
