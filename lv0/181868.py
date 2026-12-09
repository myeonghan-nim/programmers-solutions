def solution(my_string):
    # 인자 없는 split()은 연속된 공백을 하나로 보고 앞뒤 공백도 무시하며 단어만 골라낸다
    # 시간 복잡도: O(n), n은 my_string의 길이
    return my_string.split()
