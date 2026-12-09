def solution(low, high):
    # 0과 5로만 된 수는 이진수의 1을 5로 바꾼 수와 일대일로 대응하고 크기 순서도 같으므로, 1부터 차례로 만들어 high를 넘기 전까지 범위 안의 수만 모은다. 하나도 없으면 [-1]
    # 시간 복잡도: O(2^d * d), d는 high의 자릿수
    result = []
    i = 1
    while (x := int(f"{i:b}".replace("1", "5"))) <= high:
        if x >= low:
            result.append(x)
        i += 1
    return result or [-1]
