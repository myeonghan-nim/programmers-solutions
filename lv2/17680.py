from collections import OrderedDict


def solution(cache_size, cities):
    # LRU 캐시를 OrderedDict로 흉내 낸다. 맨 앞이 가장 오래전에 쓴 도시, 맨 뒤가 방금 쓴 도시가 되도록, 도시를 쓸 때마다 맨 뒤로 옮기거나 새로 넣는다. 새로 넣어 cache_size를 넘으면 맨 앞을 버린다. cache_size가 0이면 넣자마자 버려져 매번 miss가 된다.
    # 시간 복잡도: O(len(cities))
    cache = OrderedDict()
    answer = 0
    for city in cities:
        city = city.lower()
        if city in cache:
            cache.move_to_end(city)
            answer += 1
        else:
            cache[city] = None
            if len(cache) > cache_size:
                cache.popitem(last=False)
            answer += 5
    return answer
