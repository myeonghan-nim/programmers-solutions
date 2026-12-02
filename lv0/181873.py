def solution(my_string, alp):
    # replace는 일치하는 모든 자리를 바꾸므로 alp가 여러 번 나와도 한 번의 호출로 끝난다
    return my_string.replace(alp, alp.upper())
