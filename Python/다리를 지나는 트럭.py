# https://school.programmers.co.kr/learn/courses/30/lessons/42583

from collections import deque

def solution(bridge_length, weight, truck_weights):
    answer = 0
    bridge = deque([0] * bridge_length)  # 다리 길이만큼 0으로 채움
    total_w = 0
    truck_weights = deque(truck_weights)

    while bridge:
        answer += 1

        out = bridge.popleft()   # 다리 끝에서 트럭 나감
        total_w -= out

        if truck_weights:
            if total_w + truck_weights[0] <= weight:
                t = truck_weights.popleft()
                bridge.append(t)
                total_w += t
            else:
                bridge.append(0)
    
    return answer
