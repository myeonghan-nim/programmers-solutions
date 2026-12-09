def solution(arr):
    # +로 하나씩 이어 붙이면 매번 새 문자열이 만들어지므로 한 번에 합치는 join을 쓴다. 사이에 끼울 글자가 없어 구분자는 빈 문자열이다
    # 시간 복잡도: O(n), n은 arr의 전체 글자 수
    return "".join(arr)
