// Enumerate unique maximal straight-stroke sets with full height, <=5 strokes.
#include <iostream>
#include <algorithm>
#include <map>
#include <array>
#include <vector>
using namespace std; using U=unsigned long long; using W=__uint128_t;
struct S {U mask;int lo,hi,b,t,v,tr[5][3];}; S s[100]; int p[100][100],n,ids[5]; U cm[4];
using Key=array<int,10>; vector<Key> target; vector<U> matches; map<array<int,3>,array<U,7>> hist;
void evaluate(int k,U mask,W chosen,int lo,int hi,int b,int t,int v){
 if(!b||!t)return;
 int root[5],pt[10],arms[10],m=0; for(int i=0;i<k;i++)root[i]=i;
 auto find=[&](int i){while(root[i]!=i)i=root[i];return i;};
 for(int i=0;i<k;i++)for(int j=0;j<i;j++){int q=p[ids[i]][ids[j]];if(q<0)continue;root[find(i)]=find(j);int z=0;while(z<m&&pt[z]!=q)z++;if(z==m){pt[m]=q;arms[m++]=0;}arms[z]|=(1<<i)|(1<<j);}
 int K=0,inter=0;for(int i=0;i<k;i++)K+=root[i]==i;for(int i=0;i<m;i++)inter+=__builtin_popcount(arms[i])-1;int beta=inter-k+K;
 int sym=0;for(int j=0;j<3;j++){W x=0;bool ok=true;for(int i=0;i<k;i++){int z=s[ids[i]].tr[lo+hi][j];if(z<0){ok=false;break;}x|=W(1)<<z;}if(ok&&x==chosen)sym|=1<<j;}
 int c[4];for(int j=0;j<4;j++)c[j]=__builtin_popcountll(mask&cm[j]);
 auto &h=hist[{k,K,hi-lo}];h[0]++;h[1]+=sym!=0;h[2]+=v;h[3]+=c[2]>0;h[4]+=beta>0;h[5]+=(sym&4)!=0;h[6]+=(sym&1)!=0;
 Key a={k,hi-lo,sym,K,beta,v,c[0],c[1],c[2],c[3]};for(unsigned i=0;i<target.size();i++)if(a==target[i])matches[i]++;
}
void dfs(int k,int start,U mask,W chosen,int lo,int hi,int b,int t,int v){
 if(k)evaluate(k,mask,chosen,lo,hi,b,t,v);if(k==5)return;
 for(int j=start;j<n;j++){bool ok=true;for(int i=0;i<k;i++)if(p[j][ids[i]]==-2){ok=false;break;}if(!ok)continue;ids[k]=j;auto &a=s[j];dfs(k+1,j+1,mask|a.mask,chosen|(W(1)<<j),min(lo,a.lo),max(hi,a.hi),b|a.b,t|a.t,v|a.v);}
}
int main(){cin>>n;for(auto &x:cm)cin>>x;for(int i=0;i<n;i++){auto &a=s[i];cin>>a.mask>>a.lo>>a.hi>>a.b>>a.t>>a.v;for(auto &row:a.tr)for(auto &x:row)cin>>x;}for(int i=0;i<n;i++)for(int j=0;j<n;j++)cin>>p[i][j];int q;cin>>q;target.resize(q);matches.resize(q);for(auto &a:target)for(auto &v:a)cin>>v;dfs(0,0,0,0,3,-1,0,0,0);for(auto &[a,b]:hist){cout<<"R";for(int x:a)cout<<' '<<x;for(U x:b)cout<<' '<<x;cout<<'\n';}for(int i=0;i<q;i++)cout<<"M "<<i<<' '<<matches[i]<<'\n';}
