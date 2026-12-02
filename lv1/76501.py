def solution(absolutes, signs):
    # absolutes에는 절댓값만 들어 있으므로 signs가 False인 수만 부호를 뒤집어 실제 값을 되살린 뒤 더한다
    # 시간 복잡도: O(n)
    return sum(n if positive else -n for n, positive in zip(absolutes, signs))
