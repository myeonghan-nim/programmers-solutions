def solution(x, n):
    # i번째 칸에 x의 (i+1)배를 넣으면 x부터 x씩 커지는 수 n개가 된다
    # 시간 복잡도: O(n)
    return [x * (i + 1) for i in range(n)]
