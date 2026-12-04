def solution(arr):
    # 영역을 네 조각으로 나눠 각각을 먼저 압축한다. 네 조각이 모두 같은 수 하나로 압축됐다면 이 영역 전체가 그 수뿐이라는 뜻이므로 하나로 합치고, 아니면 네 조각에 남은 개수를 그대로 더한다.
    # 시간 복잡도: O(N^2) (N은 arr의 한 변 길이, 칸마다 한 번씩만 본다)
    def compress(row, col, size):
        if size == 1:
            return (1, 0) if arr[row][col] == 0 else (0, 1)
        half = size // 2
        zeros = ones = 0
        for sub_row in (row, row + half):
            for sub_col in (col, col + half):
                sub_zeros, sub_ones = compress(sub_row, sub_col, half)
                zeros += sub_zeros
                ones += sub_ones
        # 조각마다 수가 적어도 하나는 남으므로, 합이 (4, 0)이나 (0, 4)라면 네 조각이 모두 같은 수 하나로 압축된 것이다.
        if (zeros, ones) in ((4, 0), (0, 4)):
            return zeros // 4, ones // 4
        return zeros, ones

    return list(compress(0, 0, len(arr)))
