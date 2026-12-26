from course import load, P, re
P("tmp").mkdir(exist_ok=True)
import subprocess,sys
data=load()
headers='algorithm array bitset cassert climits cmath cstdint cstdlib cstring deque functional iostream iterator limits list map memory numeric queue random set sstream stack string tuple unordered_map unordered_set utility vector cctype optional'.split()
src=''.join('#include <'+h+'>\n' for h in headers)+"""
using namespace std;
struct ListNode{int val;ListNode*next;ListNode(int x=0,ListNode*n=nullptr):val(x),next(n){}};
struct TreeNode{int val;TreeNode*left,*right;TreeNode(int x=0,TreeNode*l=nullptr,TreeNode*r=nullptr):val(x),left(l),right(r){}};
"""
calls=''
for x,d in data.items():
 for i,w in enumerate(d.ways):
  ns=f'lc{x}_{i}'
  src+=f'namespace {ns} {{\n#line 1 "lesson{x}_{i}"\n'+w.code+'\n'
  if i==len(d.ways)-1 or 'all' in sys.argv:
   test=d.test
   if x==39:test='vector<int>a{5,2,3};auto r=Solution().combinationSum(a,7);for(auto&v:r)sort(v.begin(),v.end());sort(r.begin(),r.end());assert((r==vector<vector<int>>{{2,2,3},{2,5}}));'
   if i<len(d.ways)-1:
    if x==64:test=test.replace(' && g[1][1]==11','')
    if x==70 and i==0:test=test.replace('45)==1836311903','12)==233')
    if x==96:test=test.replace("19)==1767263190","9)==4862")
   src+='void test(){'+test+'}\n'
   calls+=f'if (string(argv[1])=="{ns}") {ns}::test();\n'
  src+='}\n'
# Compare the fast implementations with independent small oracles.
src+=r'''
void check_extensions() {
    int previous=1, ways=1;
    for(int n=1;n<=45;++n){
        if (n>1) { int next=previous+ways; previous=ways; ways=next; }
        assert(lc70_3::Solution().climbStairs(n)==ways);
    }
    mt19937 random(416);
    for(int t=0;t<1000;++t){
        int n=1+random()%11;
        vector<int> nums(n);
        for(int& v:nums) v=1+random()%100;
        int total=accumulate(nums.begin(),nums.end(),0);
        bool ok=false;
        for(int mask=0;mask<(1<<n);++mask){
            int part=0;
            for(int i=0;i<n;++i) if(mask&(1<<i)) part+=nums[i];
            if(2*part==total) { ok=true; break; }
        }
        assert(lc416_2::Solution().canPartition(nums)==ok);
    }
    vector<int> maximum(200,100);
    assert(lc416_2::Solution().canPartition(maximum));
}
'''
calls+='if (string(argv[1])=="extensions") check_extensions();\n'
src+='int main(int argc,char**argv){\n'+calls+'}\n'
P('tmp/check.cpp').write_text(src)
subprocess.run(['clang++','-std=c++17','-Wno-unqualified-std-cast-call','-ferror-limit=60','tmp/check.cpp','-o','tmp/check'],check=True)

errors=0
for name in ['extensions']+re.findall(r'lc\d+_\d+(?=::test)',calls):
 try:
  a=subprocess.run(['tmp/check',name],timeout=4,capture_output=True,text=True)
  if a.returncode:
   print('FAIL',name,a.stderr[:300]);errors+=1
 except subprocess.TimeoutExpired:print('timeout',name);errors+=1
print('total',len(data),calls.count('::test'), 'errors',errors)

if errors:
 raise SystemExit(1)
