// Retain exterior old pairs whose circle intersections may belong to K.

#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>

using Coord=std::array<std::int64_t,12>;
using Bound=std::array<std::int64_t,4>;
using Wide=__int128_t;
using Integer=std::int64_t;
constexpr Integer SCALE=Integer{1}<<30;
constexpr Wide MAX_DIST=Wide{4}*SCALE*SCALE;
constexpr int EXPS[6]={1,5,11,13,17,19};

int mod(Integer v,int p) {
    int r=v%p;
    return r<0?r+p:r;
}

int power(int x,int k,int p) {
    int value=1;
    while (k) {
        if (k%2) value=mod(Integer{value}*x,p);
        x=mod(Integer{x}*x,p);
        k/=2;
    }
    return value;
}

bool prime(int p) {
    for (int d=2;d*d<=p;++d) if (p%d==0) return false;
    return true;
}

struct ResidueField {
    int p;
    std::vector<bool> accepts;
    std::array<std::vector<int>,6> first,second;
};

ResidueField project(const std::vector<Coord>& points,int p,int raw_scale) {
    int root=0;
    for (int g=2;g<p;++g) {
        int candidate=power(g,(p-1)/42,p);
        if (power(candidate,21,p)!=1 && power(candidate,14,p)!=1 && power(candidate,6,p)!=1) {
            root=candidate;
            break;
        }
    }
    assert(root && power(root,42,p)==1);
    std::vector<bool> squares(p,false),accepts(p,false);
    for (int x=0;x<p;++x) squares[mod(Integer{x}*x,p)]=true;
    const int four=mod(4LL*raw_scale*raw_scale,p);
    for (int d=0;d<p;++d) accepts[d]=squares[mod(3LL*d*(four-d),p)];
    ResidueField out{p,accepts,{},{}};
    for (int k=0;k<6;++k) {
        int image=power(root,EXPS[k],p);
        int conj=power(root,42-EXPS[k],p);
        out.first[k].reserve(points.size());
        out.second[k].reserve(points.size());
        for (Coord point : points) {
            int a=0,b=0;
            for (int i=11;i>=0;--i) {
                a=mod(Integer{a}*image+point[i],p);
                b=mod(Integer{b}*conj+point[i],p);
            }
            out.first[k].push_back(a);
            out.second[k].push_back(b);
        }
    }
    return out;
}

Wide lower_squared_axis(Integer a,Integer b,Integer c,Integer d) {
    Wide x=Wide{a}-d,y=Wide{b}-c;
    if (x<=0 && y>=0) return 0;
    return x>0 ? x*x : y*y;
}

int main(int argc,char** argv) {
    assert(argc==4);
    std::ifstream exact(argv[1]),boxes(argv[2]);
    int n,raw_scale,m,known;
    exact>>n>>raw_scale;
    boxes>>m>>known;
    assert(exact && boxes && n==m && n>0 && n<10000 && raw_scale>0 && known>=0);
    std::vector<Coord> points(n);
    std::vector<Bound> enclosure(n);
    for (int i=0;i<n;++i) {
        for (Integer& x : points[i]) exact>>x;
        for (Integer& x : enclosure[i]) boxes>>x;
        auto [a,b,c,d]=enclosure[i];
        assert(exact && boxes && a<=b && c<=d);
        assert(-1024*SCALE<=a && b<=1024*SCALE && -1024*SCALE<=c && d<=1024*SCALE);
    }
    std::vector<bool> covered(n*n,false);
    for (int i=0;i<known;++i) {
        int count;
        boxes>>count;
        assert(boxes && 2<=count && count<=n);
        std::vector<int> rows(count);
        for (int& x : rows) {
            boxes>>x;
            assert(boxes && 0<=x && x<n);
        }
        for (int a=0;a<count;++a) for (int b=a+1;b<count;++b) {
            assert(rows[a]<rows[b]);
            covered[rows[a]*n+rows[b]]=true;
        }
    }
    std::vector<ResidueField> fields;
    for (int p=1009;fields.size()<16;p+=42) {
        if (prime(p)) fields.push_back(project(points,p,raw_scale));
    }
    std::ofstream out(argv[3]);
    assert(out);
    int module=0,far=0,kept=0;
    std::array<int,16> ruled_out{};
    for (int i=0;i<n;++i) for (int j=i+1;j<n;++j) {
        if (covered[i*n+j]) {
            ++module;
            continue;
        }
        auto [a,b,c,d]=enclosure[i];
        auto [e,f,g,h]=enclosure[j];
        if (lower_squared_axis(a,b,e,f)+lower_squared_axis(c,d,g,h)>MAX_DIST) {
            ++far;
            continue;
        }
        bool rejected=false;
        for (int t=0;t<16;++t) {
            const auto& field=fields[t];
            for (int k=0;k<6;++k) {
                int aa=field.first[k][i]-field.first[k][j];
                int bb=field.second[k][i]-field.second[k][j];
                if (!field.accepts[mod(Integer{aa}*bb,field.p)]) {
                    ++ruled_out[t];
                    rejected=true;
                    break;
                }
            }
            if (rejected) break;
        }
        if (!rejected) {
            out<<i<<' '<<j<<'\n';
            ++kept;
        }
    }
    assert(out);
    std::cout<<"Old pairs with known module intersection: "<<module<<'\n'
             <<"More than two apart by interval: "<<far<<'\n';
    for (int t=0;t<16;++t) std::cout<<"Non-square modulo "<<fields[t].p<<": "<<ruled_out[t]<<'\n';
    std::cout<<"Pairs for exact power-basis reconstruction: "<<kept<<'\n';
}
