// g++ -O3 -march=native -ffast-math -fopenmp Matched.cpp -o matched
// 记录末半段两个等长窗口。频率用未折叠相位的增量计算。
#include <cmath>
#include <cstdio>
#include <random>
#include <vector>
#include <string>
using namespace std;
using V=vector<double>;
double sd(const V& v){double m=0,s=0;for(double a:v)m+=a/v.size();for(double a:v)s+=(a-m)*(a-m)/v.size();return sqrt(s);}
int main(int argc, char**){
 bool shift=argc>1;
 vector<string> rows(3*2*17*8);
 #pragma omp parallel for schedule(dynamic) num_threads(7)
 for(int r=0;r<(int)rows.size();r++){
 int seed=r%8,k=r/8%17,d=r/136%2?8:4,L=16<<(r/272),N=L*L;
 double K=.03*k;
 mt19937 gen((shift?93400:72400)+seed+100*L);uniform_real_distribution<double> un(-1,1);
 V p(N),freq(N),sn(N),cs(N),start(N),vel(N),a(N),b(N);
 for(int i=0;i<N;i++){p[i]=M_PI*un(gen);freq[i]=.2+(shift?.09:.06)*un(gen);}
 double accum[11]={},sq[11]={};int cnt=0;
 for(int t=0;t<2400;t++){
 if(t==1200||t==1800)start=p;
 for(int i=0;i<N;i++){sn[i]=sin(p[i]);cs[i]=cos(p[i]);}
 bool m=t>=1200&&t%6==0;
 double v[11]={};
 if(m){
 cnt++;double x=0,y=0,mx[3]={},my[3]={};
 for(int i=0;i<N;i++){
 a[i]=sqrt(1+.8*sn[i]);b[i]=sqrt(1-.8*sn[i]);x+=a[i];y+=b[i];
 int u=1-2*(i%2),w=1-2*((i/L)%2),signs[]={u*w,u,w};
 for(int j=0;j<3;j++){mx[j]+=cs[i]*signs[j];my[j]+=sn[i]*signs[j];}
 }
 v[0]=abs(x*x-y*y)/(x*x+y*y);
 for(int j=d==4?0:1;j<(d==4?1:3);j++)v[4]+=mx[j]*mx[j]+my[j]*my[j];
 v[4]=sqrt(v[4])/N;double st=0,ct=0;
 for(int i=0;i<N;i++){st+=sn[i];ct+=cs[i];}
 v[5]=.8*abs(st)/N;v[8]=sqrt(st*st+ct*ct)/N;
 for(int s:{2,3}){
 double val=0;
 for(int i=0;i<N;i++){
 double ax=0,by=0,ss=0,cc=0;
 for(int l=0;l<s;l++)for(int h=0;h<s;h++){
 int j=((i/L+l)%L)*L+(i+h)%L;ax+=a[j];by+=b[j];ss+=sn[j];cc+=cs[j];}
 v[4+s]+=.8*abs(ss)/(s*s*N);v[7+s]+=sqrt(ss*ss+cc*cc)/(s*s*N);val+=abs(ax*ax-by*by)/(ax*ax+by*by);}
 v[s-1]=val/N;}
 }
 for(int i=0;i<N;i++){
 int l=(i/L)*L+(i+L-1)%L,h=(i/L)*L+(i+1)%L;
 auto sum=[&](const V& x){double a=x[l]+x[h]+x[(i+L)%N]+x[(i+N-L)%N];
 if(d==8)a+=x[(l+L)%N]+x[(l+N-L)%N]+x[(h+L)%N]+x[(h+N-L)%N];return a;};
 double c=sum(cs)/d,s=sum(sn)/d;
 if(m)v[3]+=(1+cs[i]*c+sn[i]*s)/2/N;
 p[i]+=freq[i]+K*(sn[i]*c-cs[i]*s);
 }
 if(m)for(int j=0;j<11;j++){accum[j]+=v[j];sq[j]+=v[j]*v[j];}
 if(t==1799||t==2399){
 for(int i=0;i<N;i++)vel[i]=(p[i]-start[i])/600;
 char line[256];sprintf(line,"%d,%d,%.3f,%d,%d,%.10g",L,d,K,seed,t+1,sd(vel)/sd(freq));rows[r]+=line;
 for(int j=0;j<11;j++){double mu=accum[j]/cnt;sprintf(line,",%.10g,%.10g",mu,N*(sq[j]/cnt-mu*mu));rows[r]+=line;accum[j]=sq[j]=0;}
 rows[r]+="\n";cnt=0;}
 }}
 FILE* out=fopen(shift?"shift.csv":"matched.csv","w");fprintf(out,"L,d,K,seed,end,D,global_eta,Vg,eta2,V2,eta3,V3,E,Ve,R,Vr,Qg,VQg,Q2,VQ2,Q3,VQ3,Cg,VCg,C2,VC2,C3,VC3\n");for(auto& s:rows)fputs(s.c_str(),out);fclose(out);
}
