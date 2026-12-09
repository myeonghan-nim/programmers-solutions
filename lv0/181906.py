def solution(my_string, is_prefix):
    # 접두사는 문자열 어딘가에 들어 있기만 해서는 안 되고 맨 앞에서 시작해야 하므로 in이 아닌 startswith로 확인한다
    # 시간 복잡도: O(m), m은 is_prefix의 길이
    return int(my_string.startswith(is_prefix))
