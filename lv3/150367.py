def solution(numbers):
    # 이진수를 길이 2^k - 1로 앞에 0을 채우면 포화 이진트리의 중위 순회가 된다. 가운데가 루트이고 양쪽 절반이 왼쪽·오른쪽 서브트리다. 더미 노드(0) 아래에 실제 노드(1)가 있으면 표현할 수 없다.
    # 시간 복잡도: O(len(numbers) * B) (B: 이진수 길이, 63 이하)
    def is_valid(bits):
        if len(bits) == 1:
            return True
        mid = len(bits) // 2
        left, right = bits[:mid], bits[mid + 1 :]
        if bits[mid] == "0":
            return "1" not in left and "1" not in right
        return is_valid(left) and is_valid(right)

    result = []
    for number in numbers:
        bits = bin(number)[2:]
        full_length = 1
        while full_length < len(bits):
            full_length = full_length * 2 + 1
        result.append(1 if is_valid(bits.zfill(full_length)) else 0)

    return result
