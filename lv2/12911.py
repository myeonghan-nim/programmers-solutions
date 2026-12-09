def solution(n):
    # 1의 개수가 같으면서 n보다 큰 가장 작은 수는, n의 가장 낮은 1 덩어리에서 맨 위 1을 한 칸 올리고 나머지 1들을 맨 아래로 내린 수다.
    # 시간 복잡도: O(1)
    lowest_one = n & -n
    carried = n + lowest_one  # 가장 낮은 1 덩어리가 받아올림되어 그 바로 위 0 자리에 1 하나만 남는다
    # carried ^ n에는 덩어리와 올라간 자리를 합쳐 (덩어리 크기 + 1)개의 1이 있다. 이를 맨 아래로 내리고(// lowest_one) 두 개를 덜어 내면(>> 2) 아래로 보낼 나머지 1들이 된다
    return (((carried ^ n) >> 2) // lowest_one) | carried
