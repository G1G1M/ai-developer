# 340201 · [PCCE 기출문제] 7번 / 버스
# https://school.programmers.co.kr/learn/courses/30/lessons/340201
# 빈칸을 채우는 문제: 사이트에는 빈칸에 들어갈 부분만 적는다

def func1(num):
    if 0 > num:
        return 0
    else:
        return num

def func2(num):
    if num > 0:
        return 0
    else:
        return num

def func3(station):
    num = 0
    for people in station:
        if people == "Off":
            num += 1
    return num
    
def func4(station):
    num = 0
    for people in station:
        if people == "On":
            num += 1
    return num

    
def solution(seat, passengers):
    num_passenger = 0
    for station in passengers:
        num_passenger += func
        num_passenger -= func
    answer = func
    return answer


# 확인할 때: 괄호 안에 문제의 예제 값을 넣고 아래 줄의 맨 앞 #을 지운다
# print(solution())
