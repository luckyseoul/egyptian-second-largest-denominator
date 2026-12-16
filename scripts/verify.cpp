// C++17.  g++ -O3 -fopenmp verify.cpp -o verify && ./verify
// OpenMP optional. Peak RAM near 380 MB. No input, randomization, or network.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
using namespace std;
using i64 = int64_t;
void check(bool b) { if(!b) throw runtime_error("verification failed"); }

void basis(){
    constexpr int M=43243200;
    // Only subset sums <=3M are needed, and every weight is positive.
    vector<uint64_t> bits(3*M/64+1);
    bits[0]=1;
    for(int k=1;k<=75;k++) if(M%k==0){
        int w=M/k, delta=w/64, s=w%64;
        for(int i=int(bits.size())-1;i>=delta;i--){
            uint64_t b=bits[i-delta]<<s;
            if(s && i>delta) b|=bits[i-delta-1]>>(64-s);
            bits[i]|=b;
        }
    }
    for(int i=M/100*37;i<=3*M;i++) check(bits[i/64]>>(i%64)&1);
    cout<<"Base interval OK\n";
    for(auto [p,t]: vector<pair<int,int>>{{17,5},{19,6},{23,6},{29,6},{31,6},{37,8}}){
        vector<bool> ok(p); ok[0]=true;
        for(int i=1;i<=t;i++){
            check(M%i==0);
            int a=1; while(i*a%p!=1) a++;
            auto old=ok;
            for(int z=0;z<p;z++) if(old[z]) ok[(z+a)%p]=true;
        }
        for(int z=0;z<p;z++) check(ok[z]);
    }
    cout<<"Prime extensions OK\n";
}

void harmonic(int K,int bound){
    constexpr i64 L=1000000000;
    // Compute rigorous upper bounds rounded upward to a billionth per term.
    for(int b=1;b<=K;b+=2) for(int q=3;q<=K+1;q++){
        if(q<=K){
            bool prime=true;
            for(int i=2;i*i<=q;i++) if(q%i==0) prime=false;
            if(!prime) continue;
        }
        int n=b*(q<=K?q:1), phi=0;
        for(int i=1;i<=n;i++) if(gcd(i,n)==1) phi++;
        i64 s=0;
        for(int j=1;j<=K;j++) if(gcd(j,n)==1) s+=(L+j-1)/j;
        check(100*s*n*(q>K?K+1:1) < L*bound*phi*(q>K?K:1));
    }
    cout<<"Harmonic bound OK for K="<<K<<"\n";
}

constexpr i64 N=3000000000LL;
vector<int> primes;
// A true return certifies all maximal prime powers <= y.
// Early false returns can only make finding a witness harder.
bool smooth(i64 n, int y){
    if(n<=y) return true;
    for(int p:primes){
        if(p>200 && y>10000) return false;
        if(i64(p)*p>n) return false;
        if(n%p) continue;
        i64 pw=1;
        do{
            pw*=p; if(pw>y) return false;
            n/=p;
        }while(n%p==0);
        if(n<=y) return true;
    }
    return false;
}
int witness(i64 q){
    for(int j=1;j<=200;j++) if(smooth(q*j-1,(q-1)/75)) return j;
    return 0;
}

int main(){
    basis();
    harmonic(85,630);
    harmonic(150,711);
    vector<bool> skip(N+1);
    for(i64 p=2;p*p<=N;p++) if(!skip[p]){
        primes.push_back(int(p));
        for(i64 j=p*p;j<=N;j+=p) skip[j]=true;
    }
    for(int p:primes) for(i64 r=i64(p)*p;r<=N;r*=p) skip[r]=false;
    int count=0, high=0;
    for(int d=6001;d<=450000;d+=2){
        int j=witness(d);
        check(j>0); high=max(high,j); count++;
    }
    cout<<"Small odd integers "<<count<<" max j "<<high<<endl;
    int failed=0;
    count=high=0;
    const auto &mask=skip;
    #pragma omp parallel for num_threads(7) schedule(dynamic,10000) reduction(+:count,failed) reduction(max:high)
    for(i64 q=6001;q<=N;q+=2) if(!mask[q]){
        int j=witness(q);
        if(j==0) failed++;
        high=max(high,j); count++;
    }
    cout<<"Odd prime powers "<<count<<" max j "<<high<<" failures "<<failed<<endl;
    check(failed==0);
}
