// https://school.programmers.co.kr/learn/courses/30/lessons/12906
// 스택/큐 란에 있었지만 굳이 싶어 vector 사용

#include <vector>
#include <iostream>

using namespace std;

vector<int> solution(vector<int> arr) 
{
    vector<int> answer;
    
    for(int i=0; i<arr.size(); i++){
        if(i == 0){
            answer.push_back(arr[i]);
        }
        else{
            if(arr[i-1] != arr[i]){
                answer.push_back(arr[i]);
            }
        }
    }

    return answer;
}