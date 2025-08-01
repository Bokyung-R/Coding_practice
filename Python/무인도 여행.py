# https://school.programmers.co.kr/learn/courses/30/lessons/154540

def solution(maps):
    answer = []
    row = len(maps)
    col = len(maps[0])
    
    # 방문 여부 확인 / 안들렸으면 0, 들렸으면 1
    visited = [[0] * col for _ in range(row)]   
    
    directions = [(-1,0), (1,0), (0,-1), (0,1)]         
    
    def bfs(x, y):
        q =[]
        q.append((x, y))
        visited[x][y] = 1
        total = int(maps[x][y])
        
        while q:
            cur_x, cur_y = q.pop()
            for dx, dy in directions:
                next_x = cur_x + dx
                next_y = cur_y + dy
                if 0 <= next_x < row and 0 <= next_y < col:
                    if (visited[next_x][next_y] == 0) and (maps[next_x][next_y] != 'X'):
                        visited[next_x][next_y] = 1
                        total += int(maps[next_x][next_y])
                        q.append((next_x, next_y))
        return total
    
    for i in range(row):
        for j in range(col):
            if (visited[i][j] == 0) and (maps[i][j] != 'X'):
                val = bfs(i, j)
                answer.append(val)
    
    if answer:
        return sorted(answer)
    else:
        return [-1]

