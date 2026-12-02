def solution(phone_number):
    # 전화번호 길이가 4 이상이라 len - 4가 음수가 되지 않고, 길이가 4면 별 없이 번호 전체가 그대로 남는다
    # 시간 복잡도: O(len(phone_number))
    return "*" * (len(phone_number) - 4) + phone_number[-4:]
