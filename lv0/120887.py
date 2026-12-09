def solution(i, j, k):
    # 한 수에 k가 여러 번 나오면(예: 11의 1) 그만큼 모두 세야 하므로 수가 아니라 자릿수 글자 단위로 센다
    # 시간 복잡도: O((j - i) * log j)
    return sum(str(num).count(str(k)) for num in range(i, j + 1))
