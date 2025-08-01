// https://school.programmers.co.kr/learn/courses/30/lessons/42586?language=cpp

#include <string>
#include <vector>
#include <queue>
#include <iostream>
#include <cmath>

using namespace std;

vector<int> solution(vector<int> progresses, vector<int> speeds) {
    queue<int> work;
    vector<int> answer;
    
    int n = progresses.size();
    
    for (int i = 0; i < n; i++) {
        // 여기서 테스트케이스 11번 오류 났었음
        // 원래 코드 : work.push(ceil((100 - progresses[i]) / speeds[i]));
        // double 해주고 ceil을 해야 정확한 날짜 계산이 됨
        work.push(ceil((double)(100 - progresses[i]) / speeds[i]));
    }

    while(! work.empty()){
        int day = work.front();
        int cnt = 0;
        while(! work.empty() && work.front() <= day){
            cnt ++;
            work.pop();
        }
        if(cnt >0){
            answer.push_back(cnt);
        }
        
    }

    return answer;
}