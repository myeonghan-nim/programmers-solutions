def solution(a, b):
    # 이어 붙이기는 덧셈이 아니라 글자 연결이므로 문자열로 바꿔 붙인 뒤 다시 정수로 바꿔 비교한다. 두 값이 같으면 어느 쪽을 골라도 같다
    # 시간 복잡도: O(1)
    return max(int(str(a) + str(b)), int(str(b) + str(a)))
