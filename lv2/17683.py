def merge_sharps(melody):
    # "C#"을 그대로 두면 "ABC"가 "ABC#" 안에서 찾아져 버리므로, #이 붙은 음을 소문자 한 글자로 바꿔 음 하나가 글자 하나가 되게 한다.
    for note in "CDEFGAB":
        melody = melody.replace(note + "#", note.lower())
    return melody


def to_minutes(clock):
    return int(clock[:2]) * 60 + int(clock[3:])


def solution(m, musicinfos):
    # 곡마다 재생 시간만큼 실제로 흘러나온 멜로디를 만들고(악보를 이어 붙인 뒤 재생 시간 길이로 자른다), 기억한 멜로디가 그 안에 들어 있는지 확인한다.
    # 시간 복잡도: O(len(musicinfos) * 재생 시간) (재생 시간은 최대 1440분, 부분 문자열 검색은 평균적으로 선형)
    remembered = merge_sharps(m)
    answer = "(None)"
    longest = 0
    for info in musicinfos:
        start, end, title, sheet = info.split(",")
        duration = to_minutes(end) - to_minutes(start)
        sheet = merge_sharps(sheet)
        played = (sheet * (duration // len(sheet) + 1))[:duration]
        # 재생 시간이 같으면 먼저 입력된 곡을 남겨야 하므로 더 길 때만 바꾼다.
        if remembered in played and duration > longest:
            answer = title
            longest = duration
    return answer
