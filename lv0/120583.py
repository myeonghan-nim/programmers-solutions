def solution(array, n):
    # n이 array에 없으면 count가 0을 돌려주므로 없는 경우를 따로 처리하지 않아도 된다
    # 시간 복잡도: O(n), n은 array의 길이
    return array.count(n)
