// A separate path: sample (a,b) freely, use Newton recurrence modulo 65521.
// No random library, symbolic packages, imported rank tables or Python code.
#include <cstdint>
#include <iostream>
#include <vector>
#include <stdexcept>
using namespace std;
const int P=65521;
int mod(int64_t x){return int((x%P+P)%P);}
int power(int a,int b){int v=1;while(b){if(b&1)v=mod(int64_t(v)*a);a=mod(int64_t(a)*a);b/=2;}return v;}
uint64_t state=1701988;
int draw(){state^=state<<13;state^=state>>7;state^=state<<17;return state%P;}
using row=vector<int>;
void gen(int n,int bound,row &tmp,vector<row>&out){
    if(n==0){out.push_back(tmp);return;}
    for(int j=bound;j>=3;j-=2)if(j<=n){
        tmp.push_back(j);gen(n-j,j,tmp,out);tmp.pop_back();
    }
}
int main(){
    for(int r=1;r<=4;++r){
        int limit=r==1?10:r==2?25:55;
        for(int w=(r==4?55:3);w<=limit;++w){
            vector<row> terms;row tmp;gen(w,w%2?w:w-1,tmp,terms);
            int n=terms.size(),R=0;
            if(!n)continue;
            vector<row> basis(n);
            for(int trial=0;trial<n+9 && R<n;trial++){
                row m(w+1);
                for(int b=0;b<r;b++){
                    int64_t u=draw(),v=draw();
                    row s(w+1);s[0]=3;s[2]=mod(2*u);
                    for(int j=3;j<=w;j++){
                        s[j]=mod(u*s[j-2]+v*s[j-3]);
                        m[j]=mod(m[j]+s[j]); // omit invertible j^-1 column rescalings
                    }
                }
                row a(n,1);
                for(int j=0;j<n;j++)for(int t:terms[j])a[j]=mod(int64_t(a[j])*m[t]);
                for(int j=0;j<n;j++)if(a[j]){
                    if(basis[j].empty()){
                        int64_t z=power(a[j],P-2);
                        for(int k=j;k<n;k++)a[k]=mod(a[k]*z);
                        basis[j]=a;R++;break;
                    }
                    int64_t z=a[j];for(int k=j;k<n;k++)a[k]=mod(a[k]-z*basis[j][k]);
                }
            }
            if(R!=n-(w==limit && r<4))throw runtime_error("rank check failed");
            if(w==limit)cout<<"blocks "<<r<<" weight "<<w<<" rank "<<R<<"/"<<n<<endl;
        }
    }
}
