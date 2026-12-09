def solution(arr, divisor):
    # divisor로 나누어 떨어지는 수만 골라 담고 오름차순으로 정렬한다
    # 시간 복잡도: O(n log n), n은 arr의 길이
    answer = []
    for n in arr:
        if not n % divisor:
            answer.append(n)
    if not answer:
        answer.append(-1)
    answer.sort()
    return answer
