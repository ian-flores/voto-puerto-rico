// Integrate municipal offsets analytically, with stable Newton solves for each row.
#include <cmath>
#include <algorithm>
extern "C" int evaluate(int n,int m,const double *y,const double *x,const double *v,const double *last,
 const double *delta,const double *H,const double *vx,const double *R,double *out) {
 for(int b=0;b<m;++b){
   double e[4],d[4],S[3][3]={},M[2][3]={},sum[3]={},logjac=0;
   double *r=out+b*9;
   for(int j=0;j<4;++j){d[j]=delta[4*b+j];e[j]=std::exp(d[j]);}
   for(int i=0;i<n;++i){
     auto p=y+4*i;
     double u=x[i],eta=std::log(u/(1-u)),t=eta,q[4],deriv=0;
     for(int j=0;j<4;++j)t-=p[j]*d[j];
     double low=eta-*std::max_element(d,d+4),high=eta-*std::min_element(d,d+4);
     double odds=0;
     for(int iter=0;iter<60;++iter){
       odds=std::exp(t);
       double err=-u;deriv=0;
       for(int j=0;j<4;++j){
         double h=e[j]*odds;
         q[j]=h/(1+h);
         err+=p[j]*q[j];deriv+=p[j]*q[j]/(1+h);
       }
       if(std::abs(err)<1e-12)break;
       if(iter==59)return 1;
       if(err>0)high=t;else low=t;
       t-=err/deriv;
       if(iter>12||!(t>low&&t<high))t=(low+high)*.5;
     }
     logjac+=std::log(deriv/(u*(1-u)));
     double a[3]={};
     for(int j=0;j<4;++j){
       double z=std::log(p[j]/(1+odds*e[j]));
       r[1+j]+=v[i]*p[j]*q[j];
       r[5+j]+=v[i]*p[j]*(q[j]-u)/(u*(1-u));
       for(int k=0;k<3;++k)a[k]+=H[4*k+j]*z;
     }
     for(int k=0;k<3;++k){
       sum[k]+=a[k];M[0][k]+=vx[2*i]*a[k];M[1][k]+=vx[2*i+1]*a[k];
       for(int l=0;l<3;++l)S[k][l]+=a[k]*a[l];
     }
     if(last[i]){
       for(int k=0;k<3;++k)for(int l=0;l<3;++l)S[k][l]-=sum[k]*sum[l]*last[i];
       for(double &z:sum)z=0;
     }
   }
   for(int k=0;k<3;++k){
     S[k][k]+=.1;
     for(int l=0;l<3;++l)for(int i=0;i<2;++i)for(int j=0;j<2;++j)S[k][l]-=M[i][k]*R[2*i+j]*M[j][l];
   }
   double det=0;
   for(int k=0;k<3;++k)det+=S[0][k]*(S[1][(k+1)%3]*S[2][(k+2)%3]-S[2][(k+1)%3]*S[1][(k+2)%3]);
   r[0]=-.5*(n+5)*std::log(det)-logjac;
   if(!std::isfinite(r[0]))return 2;
 }
 return 0;
}
