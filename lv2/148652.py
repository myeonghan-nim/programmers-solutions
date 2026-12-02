def solution(n, left, right):
    # n번째 비트열은 다섯 칸으로 나뉘는데, 가운데(세 번째) 칸만 전부 0이고 나머지 네 칸은 n - 1번째 비트열과 똑같다. 그래서 "앞에서부터 length개 안에 있는 1의 개수"는 (온전히 들어간 칸의 1의 수) + (걸쳐 있는 칸 하나를 한 단계 아래에서 다시 센 값)이다.
    # 구간 [left, right]의 답은 앞 right개의 개수에서 앞 left - 1개의 개수를 빼서 구한다. 비트열을 실제로 만들면 길이가 5^20까지 커져서 만들 수 없다.
    # 시간 복잡도: O(n)
    def count_ones(level, length):
        if level == 0:
            return length  # 0번째 비트열 "1"에서 앞 0개 또는 1개를 센다
        block_length = 5 ** (level - 1)
        ones_per_block = 4 ** (level - 1)
        full_blocks, rest = divmod(length, block_length)

        ones_blocks = full_blocks - 1 if full_blocks > 2 else full_blocks  # 가운데 칸을 지나왔다면 그 칸에는 1이 없으므로 뺀다
        ones = ones_blocks * ones_per_block
        if full_blocks != 2:  # 걸쳐 있는 칸이 가운데 칸이면 더할 1이 없다
            ones += count_ones(level - 1, rest)
        return ones

    return count_ones(n, right) - count_ones(n, left - 1)
