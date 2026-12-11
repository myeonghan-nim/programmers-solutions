-- 우유나 요거트 행만 남겨 장바구니로 묶고, 서로 다른 상품 종류가 두 개면 둘 다 담긴 것이다
SELECT CART_ID
FROM CART_PRODUCTS
WHERE NAME IN ('Milk', 'Yogurt')
GROUP BY CART_ID
HAVING COUNT(DISTINCT NAME) = 2
ORDER BY CART_ID
