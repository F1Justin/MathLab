#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <random>
#include <string>
#include <vector>
using namespace std;
constexpr int N=1693, S=2744;
array<vector<int>,N> old,to_sites;
array<int,N> c,seen;
array<int,S> missing,delta,touched;
array<array<int,5>,S> counts;
array<double,S> weight;
int token=0;
mt19937 rng(82);

int reset(const string& row) {
    counts.fill({});
    int holes=0;
    for (int i=0;i<N;++i) {
        c[i]=row[i]-'0';
        for (int x : to_sites[i]) ++counts[x][c[i]];
    }
    for (int x=0;x<S;++x) {
        missing[x]=count(counts[x].begin(),counts[x].end(),0);
        if (!missing[x]) ++holes;
    }
    return holes;
}

double change(int a,int b,const vector<int>& component,bool apply) {
    static vector<int> affected;
    affected.clear();
    ++token;
    for (int i : component) {
        int d=c[i]==a?-1:1;
        for (int x : to_sites[i]) {
            if (touched[x]!=token) {
                touched[x]=token;
                affected.push_back(x);
                delta[x]=0;
            }
            delta[x]+=d;
        }
        if (apply) c[i]=a+b-c[i];
    }
    double gain=0;
    for (int x : affected) if (delta[x]) {
        auto &f=counts[x];
        int before=missing[x];
        int after=before-(f[a]==0)-(f[b]==0)+(f[a]+delta[x]==0)+(f[b]-delta[x]==0);
        gain+=weight[x]*((before==0)-(after==0));
        if (apply) {
            missing[x]=after;
            f[a]+=delta[x];
            f[b]-=delta[x];
        }
    }
    return gain;
}

double improve() {
    double best=0;int pa=0,pb=0,ties=0;
    vector<int> part,move;
    for (int a=0;a<5;++a) for (int b=a+1;b<5;++b) {
        int mark=++token;
        for (int v=0;v<N;++v) if ((c[v]==a||c[v]==b) && seen[v]!=mark) {
            part.clear();part.push_back(v);seen[v]=mark;
            for (size_t j=0;j<part.size();++j)
                for (int x : old[part[j]]) if ((c[x]==a||c[x]==b) && seen[x]!=mark) {
                    part.push_back(x);seen[x]=mark;
                }
            if (part.size()>N/3) continue;
            double gain=change(a,b,part,false);
            if (gain>best) ties=0;
            if (gain>1.0e-8 && gain>=best && rng()%(++ties)==0) {
                best=gain;pa=a;pb=b;move=part;
            }
        }
    }
    if (best) assert(change(pa,pb,move,true)==best);
    return best;
}

int main(int argc,char **argv) {
    assert(argc==2);
    ifstream in(argv[1]);
    int M;assert(in>>M && M>=985);
    vector<pair<int,string>> bank(M);
    for (auto &p : bank) assert(in>>p.second && p.second.size()==N);
    for (int j=0;j<10182;++j) {
        int a,b;
        assert(in>>a>>b && a>=0 && b>=0 && a<N && b<N);
        old[a].push_back(b);old[b].push_back(a);
    }
    for (int x=0;x<S;++x) {
        int d;
        assert(in>>d && d>=5);
        while (d--) {
            int i;
            assert(in>>i && 0<=i && i<N);
            to_sites[i].push_back(x);
        }
    }
    weight.fill(1.0);
    vector<vector<int>> holes;
    auto collect=[&]() {
        vector<int> row;
        for (int i=0;i<S;++i) if (!missing[i]) row.push_back(i);
        return row;
    };
    for (auto &p : bank) {
        p.first=reset(p.second);
        holes.push_back(collect());
    }
    array<int,S> failures{};
    int base=M;
    for (int j=0;j<224;++j) {
        int limit=(j%7==6 || j<20)?base:int(bank.size());
        vector<pair<double,int>> choices;
        for (int k=0;k<limit;++k) {
            double loss=0;
            for (int x : holes[k]) loss+=weight[x];
            choices.emplace_back(loss,k);
        }
        sort(choices.begin(),choices.end());
        int source=choices[(j%7==6)?(rng()%12):0].second;
        int score=reset(bank[source].second);
        int steps=0;
        while (steps<240 && improve()>0) ++steps;
        string row;
        for (int x : c) row.push_back(char('0'+x));
        int cost=reset(row);
        cout<<cost<<' '<<row<<'\n';
        holes.push_back(collect());
        bank.emplace_back(cost,row);
        for (int x : holes.back()) {
            ++failures[x];
            weight[x]*=1.25;
        }
        if (j<4 || j%10==9 || j==223) {
            int bad=0;
            for (int n : failures) if (6*n>=j+1) ++bad;
            cerr<<j+1<<" rows; "<<score<<" -> "<<cost<<" steps "<<steps
                <<" peak "<<*max_element(failures.begin(),failures.end())<<" bad "<<bad<<endl;
        }
    }
}
