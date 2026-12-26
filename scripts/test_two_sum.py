from pathlib import Path
import re,html
s=Path('output/001-two-sum.html').read_text()
codes=[html.unescape(re.sub('<[^>]*>','',c)) for c in re.findall(r'<code id="src[0-9]"[^>]*>(.*?)</code>',s,re.S)]
assert len(codes)==4
code='\n'.join(c.replace('class Solution','class Solution'+str(i)) for i,c in enumerate(codes))
Path('tmp/test.cpp').write_text('''#include <algorithm>
#include <utility>
#include <vector>
#include <unordered_map>
#include <iostream>
#include <cassert>
using namespace std;
'''+code+'''
int countTest=0;
void test(vector<int> a, int t){
    vector<int> ans;
    for(int i=0;i<(int)a.size();i++)
        for(int j=i+1;j<(int)a.size();j++)
            if(a[i]+a[j]==t){
               if(!ans.empty())return;
               ans={i,j};
            }
    if(ans.empty())return;
    for(auto r:{Solution0().twoSum(a,t),Solution1().twoSum(a,t),Solution2().twoSum(a,t),Solution3().twoSum(a,t)}){
        sort(r.begin(),r.end());
        assert(r==ans);
    }
    countTest++;
}
int main(){
    for(int n=2,k=25;n<=6;n++,k*=5){
        for(int m=0;m<k;m++){
            vector<int>a(n);
            int v=m;
            for(auto &x:a){x=v%5-2;v/=5;}
            for(int t=-4;t<=4;t++)test(a,t);
        }
    }
    test({4,2,9,5},7);test({3,3},6);test({-3,4,8,2},5);
    test({1000000000,-999999999,-1},-1000000000);
    test({-1000000000,999999999,1},1000000000);
    cout<<countTest<<" unique-answer cases passed"<<endl;
}
''')
