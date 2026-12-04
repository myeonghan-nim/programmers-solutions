import re


def head_and_number(file):
    # NUMBER는 최대 다섯 글자라서 여섯 번째 숫자부터는 TAIL이다. {1,5}로 끊지 않으면 "a123456"의 NUMBER를 123456으로 잘못 읽는다.
    head, number = re.match(r"(\D+)(\d{1,5})", file).groups()
    return head.lower(), int(number)


def solution(files):
    # 파일명에서 (소문자로 바꾼 HEAD, 정수로 바꾼 NUMBER)를 뽑아 정렬 키로 쓴다. sorted는 키가 같은 원소의 입력 순서를 유지하므로(안정 정렬) 세 번째 기준은 따로 처리하지 않아도 된다.
    # 시간 복잡도: O(N log N) (N은 파일 수, 파일명 길이는 100 이하라 상수로 본다)
    return sorted(files, key=head_and_number)
