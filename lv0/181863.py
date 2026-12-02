def solution(rny_string):
    # m과 rn이 비슷해 보인다는 설정이라 m을 rn으로 바꾸는 한 방향 치환만 하면 된다
    return rny_string.replace("m", "rn")
