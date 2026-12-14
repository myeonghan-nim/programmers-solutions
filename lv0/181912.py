def solution(int_strs, k, start, length):
    # 잘라 낸 값을 비교에도 쓰고 결과에도 담아야 하므로 := 로 한 번만 계산해 이름을 붙인다
    # 시간 복잡도: O(n), n은 int_strs의 길이
    return [value for x in int_strs if (value := int(x[start : start + length])) > k]
