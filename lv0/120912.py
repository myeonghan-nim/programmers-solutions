def solution(array):
    # 77처럼 한 수에 7이 여러 번 나오면 모두 세야 하므로, 수를 전부 이어 붙인 문자열에서 글자 7을 센다
    return "".join(map(str, array)).count("7")
