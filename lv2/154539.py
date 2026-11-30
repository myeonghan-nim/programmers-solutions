def solution(numbers):
    # 아직 뒷 큰수를 찾지 못한 원소의 위치를 스택에 쌓아 둔다. 새 숫자가 스택 맨 위 원소보다 크면 그 숫자가 바로 뒷 큰수이므로, 더 큰 원소를 만날 때까지 꺼내면서 답을 채운다. 스택에 남은 값은 아래에서 위로 갈수록 작아지므로 맨 위만 비교하면 된다
    # 시간 복잡도: O(n)
    answer = [-1] * len(numbers)
    waiting = []
    for index, number in enumerate(numbers):
        while waiting and numbers[waiting[-1]] < number:
            answer[waiting.pop()] = number
        waiting.append(index)
    return answer
