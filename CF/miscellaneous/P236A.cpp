#include <iostream>
#include <string>
#include <cctype>
using namespace std;

int main(int argc, char const *argv[])
{
    string name;
    int arr[26] = {0};
    int cnt = 0;
    cin>>name;
    for (int i = 0; i < name.length(); i++){
        int idx = tolower(name[i]) - 'a';
        if(arr[idx] == 0){
            cnt+=1;
        }
        arr[idx] += 1;
    }

    if (cnt & 1){
        cout<<"IGNORE HIM!"<<endl;
    }
    else{
        cout<<"CHAT WITH HER!"<<endl;
    }

    return 0;
}





