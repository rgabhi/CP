#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;

int main(int argc, char const *argv[])
{   string input;
    string tmp="";
    vector<int> nums;
    string token;
    getline(cin, input);
    for(char ch : input){
        if(ch == '+'){
            nums.push_back(stoi(tmp));
            tmp ="";
        } 
        else{
            tmp += ch;
        }
    }
    if(tmp != ""){
        nums.push_back(stoi(tmp));
    }
    sort(nums.begin(), nums.end());
    for(int i = 0; i < nums.size() - 1; i++){
        cout <<nums[i]<<"+";
    }
    cout<<nums[nums.size()-1];
    cout<<endl;


    return 0;
}
