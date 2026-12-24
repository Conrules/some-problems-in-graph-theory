#include <bits/stdc++.h>
using namespace std;
vector<string> rooted[12];
int n=22,limit=0;
long long total=0,calls=0,depthnodes=0;
vector<vector<int>> A;
string currepr;
long long no6=0,no5=0,no4=0;
int pfound=0;
int K,coreN,leafN;
vector<int> par,L,col,ord;
vector<array<int,2>> pairs;
int pairid[7][7], fullM, cap[7];
int suffixL[24], maxC[24];
int subset_edges[128],subsets;
int witness[24];
mt19937 rng(17022);
void buildRoot(const string&s,int &pos,int father){
    int v=A.size();A.emplace_back();if(father!=-1){A[v].push_back(father);A[father].push_back(v);}
    assert(s[pos++]=='(');while(s[pos]=='(')buildRoot(s,pos,v);assert(s[pos++]==')');
}
void buildFrom(string s,int centroidPair){
    A.clear();
    int pos=0;
    if(centroidPair){buildRoot(s,pos,-1);buildRoot(s,pos,0);}
    else buildRoot(s,pos,-1);
    assert(pos==(int)s.size()&&A.size()==n);
    ord.clear();par.clear();L.clear();
    vector<int>L0(n),dist(n,-1),parent(n,-1);
    int root=-1;
    for(int i=0;i<n;i++)if(A[i].size()>1){for(int j:A[i])L0[i]+=A[j].size()==1;if(root<0||L0[i]>L0[root]||(L0[i]==L0[root]&&A[i].size()>A[root].size()))root=i;}
    if(root<0)root=0;
    // Grow from the center with highest leaf supply, then prefer large leaf supply.
    priority_queue<pair<pair<int,int>,int>>pq;
    pq.push({{L0[root],(int)A[root].size()},root});
    vector<int> id(n,-1);
    dist[root]=0;
    while(!pq.empty()){
        int v=pq.top().second;pq.pop();
        id[v]=ord.size();ord.push_back(v);
        for(int w:A[v])if(A[w].size()>1&&dist[w]<0){parent[w]=v;dist[w]=dist[v]+1;pq.push({{L0[w],(int)A[w].size()},w});}
        L.push_back(L0[v]);par.push_back(parent[v]<0?-1:id[parent[v]]);
    }
    coreN=ord.size();leafN=n-coreN;col.resize(coreN);
    suffixL[coreN]=0;for(int i=coreN-1;i>=0;i--)suffixL[i]=suffixL[i+1]+L[i];
}
bool orient(int M){
    int miss=fullM^M;
    if(__builtin_popcount((unsigned)miss)>leafN)return false;
    int cnt[128]={};
    for(int s=1;s<subsets;s++) {int bit=s&-s;cnt[s]=cnt[s^bit]+cap[__builtin_ctz((unsigned)bit)];if(__builtin_popcount((unsigned)(miss&subset_edges[s]))>cnt[s])return false;}
    return true;
}
int colorpair(int a,int b){return a==b?0:1<<pairid[a][b];}
bool dfs(int i,int used,int M,int proper){
    depthnodes++;
    if(K-used>coreN-i+1)return false;
    if(__builtin_popcount((unsigned)(fullM^M))>coreN-i+leafN)return false;
    if(i==coreN)return orient(M);
    int pc=par[i]<0?-1:col[par[i]];
    for(int c=0;c<min(K,used+1);c++)if(!proper||c!=pc){
        if(i==0&&c!=0)continue;
        col[i]=c;cap[c]+=L[i];
        if(dfs(i+1,max(used,c+1),M|(pc<0?0:colorpair(c,pc)),proper))return true;
        cap[c]-=L[i];
    }
    return false;
}
bool feasible(int k,int proper,bool quick) {
    K=k;if(coreN<k-1)return false;
    fullM=(1<<(k*(k-1)/2))-1;subsets=1<<k;
    int p=0;for(int i=0;i<k;i++)for(int j=0;j<i;j++)pairid[i][j]=pairid[j][i]=p++;
    for(int s=0;s<subsets;s++){subset_edges[s]=0;for(int i=0;i<k;i++)if(s>>i&1)for(int j=0;j<i;j++)if(s>>j&1)subset_edges[s]|=1<<pairid[i][j];}
    if(quick){
        for(int rep=0;rep<16;rep++){
            fill(cap,cap+k,0);int M=0,used=0;
            for(int i=0;i<coreN;i++){
                int pc=par[i]<0?-1:col[par[i]], c=-1;
                // Select label with novel core edge and missing-color preference
                int best=-100;
                for(int c0=0;c0<k;c0++)if(c0!=pc){
                    int val=(pc>=0&&!(M&colorpair(c0,pc))?30:0)+(used&(1<<c0)?0:15) - min(cap[c0],k-1)*3 + (int)(rng()%25);
                    if(val>best){best=val;c=c0;}
                }
                col[i]=c;cap[c]+=L[i];used|=1<<c;if(pc>=0)M|=colorpair(pc,c);
            }
            if(orient(M))return true;
        }
    }
    fill(cap,cap+k,0);++calls;
    return dfs(0,0,0,proper);
}
void check(string s,int centroidPair){
    if(limit&&total>=limit)return;
    ++total;buildFrom(s,centroidPair);
    // With 21 edges, a pseudocomplete 7-colouring is necessarily proper.
    for(int k=(n>=23?7:6);k>=3;k--){
        if(feasible(k,1,true))break;
        if(k==6)++no6; if(k==5)++no5;if(k==4)++no4;
        if(feasible(k,0,false)){
            cout<<"GAP "<<n<<" pseudo "<<k<<" repr "<<s<<" centroidpair "<<centroidPair<<"\n";
            for(int i=0;i<coreN;i++)cout<<"core "<<ord[i]<<" label "<<col[i]<<" leaves "<<L[i]<<"\n";
            for(int i=0;i<n;i++)for(int j:A[i])if(i<j)cout<<i<<" "<<j<<"\n";
            exit(0);
        }
    }
    if(total%10000==0)cerr<<"TREE "<<total<<" no6 "<<no6<<" no5 "<<no5<<" no4 "<<no4<<" calls "<<calls<<" nodes "<<depthnodes<<"\n";
}
void genRoot(int rem,int maxsz,int minid,string acc,vector<string>&out){
    if(!rem){out.push_back("("+acc+")");return;}
    for(int k=min(maxsz,rem);k>=1;k--)for(int i=(k==maxsz?minid:0);i<(int)rooted[k].size();i++)
      genRoot(rem-k,k,i,acc+rooted[k][i],out);
}
void genCenter(int rem,int maxsz,int minid,string acc){
    if(limit&&total>=limit)return;
    if(!rem){check("("+acc+")",0);return;}
    for(int k=min(maxsz,rem);k>=1;k--)for(int i=(k==maxsz?minid:0);i<(int)rooted[k].size();i++)genCenter(rem-k,k,i,acc+rooted[k][i]);
}
int main(int argc,char**argv){
 if(argc>1)limit=atoi(argv[1]); if(argc>2)n=atoi(argv[2]);assert(n>=3&&n<=23); if(argc>3)rng.seed(atoi(argv[3]));
 rooted[1].push_back("()");
 for(int k=2;k<=n/2;k++){genRoot(k-1,k-1,0,"",rooted[k]);cerr<<"rooted "<<k<<" "<<rooted[k].size()<<"\n";}
 // unique centroid branches of size strictly less n/2; for odd n, <=floor(n/2).
 genCenter(n-1,(n-1)/2,0,"");
 if(n%2==0)for(int a=0;a<(int)rooted[n/2].size();a++)for(int b=a;b<(int)rooted[n/2].size();b++){
    if(limit&&total>=limit)break;
    check(rooted[n/2][a]+rooted[n/2][b],1);
 }
 cout<<(limit?"PREFIX ":"COMPLETE ")<<total<<" no6 "<<no6<<" no5 "<<no5<<" no4 "<<no4<<" calls "<<calls<<" nodes "<<depthnodes<<"\n";
}
