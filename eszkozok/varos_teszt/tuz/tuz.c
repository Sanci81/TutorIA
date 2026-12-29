// 3D tűz: gáz áramlása (stabil folyadékok, MacCormack), felhajtóerő, örvényerősítés, hűlés; kivetítés sugárzó gázként
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
int X,Y,Z; float dx; 
#define I(i,j,k) ((size_t)(i)+(size_t)X*((j)+(size_t)Y*(k)))
static float *mk(){return calloc((size_t)X*Y*Z,4);}
static inline float smp(const float*f,float x,float y,float z){ if(x<0)x=0;if(y<0)y=0;if(z<0)z=0;if(x>X-1.001f)x=X-1.001f;if(y>Y-1.001f)y=Y-1.001f;if(z>Z-1.001f)z=Z-1.001f;int i=x,j=y,k=z;float a=x-i,b=y-j,c=z-k;const float*p=f+I(i,j,k);size_t sx=1,sy=X,sz=(size_t)X*Y;
 return (1-c)*((1-b)*((1-a)*p[0]+a*p[sx])+b*((1-a)*p[sy]+a*p[sy+sx]))+c*((1-b)*((1-a)*p[sz]+a*p[sz+sx])+b*((1-a)*p[sz+sy]+a*p[sz+sy+sx]));}
static void adv(float*o,const float*f,const float*u,const float*v,const float*w,float dt,int mc,float*t1){ float s=dt/dx;
#pragma omp parallel for
 for(int k=0;k<Z;k++)for(int j=0;j<Y;j++)for(int i=0;i<X;i++){size_t q=I(i,j,k);o[q]=smp(f,i-s*u[q],j-s*v[q],k-s*w[q]);}
 if(mc){memcpy(t1,o,(size_t)X*Y*Z*4);
#pragma omp parallel for
 for(int k=1;k<Z-1;k++)for(int j=1;j<Y-1;j++)for(int i=1;i<X-1;i++){size_t q=I(i,j,k);float back=smp(t1,i+s*u[q],j+s*v[q],k+s*w[q]);float r=t1[q]+.5f*(f[q]-back);float px=i-s*u[q],py=j-s*v[q],pz=k-s*w[q];int a=px<0?0:px>X-2?X-2:px,b=py<0?0:py>Y-2?Y-2:py,c=pz<0?0:pz>Z-2?Z-2:pz;float mn=1e9,mx=-1e9;for(int n=0;n<8;n++){float e=f[I(a+(n&1),b+((n>>1)&1),c+(n>>2))];if(e<mn)mn=e;if(e>mx)mx=e;}o[q]=r<mn?mn:r>mx?mx:r;}}}
static float hs(int a,int b){unsigned h=a*374761393u+b*668265263u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffff)/65535.f;}
static float n1(float x,int s){int i=floorf(x);float f=x-i;f=f*f*(3-2*f);return hs(i,s)*(1-f)+hs(i+1,s)*f;}
int main(int c,char**v){int torch=atoi(v[1]);X=atoi(v[2]);Y=atoi(v[3]);Z=atoi(v[4]);dx=atof(v[5]);int ele=atoi(v[6]),fr=atoi(v[7]);float hut=atof(v[8]),bu=atof(v[9]),vc=atof(v[10]);size_t N=(size_t)X*Y*Z;
 float*u=mk(),*w=mk(),*V=mk(),*T=mk(),*a=mk(),*b=mk(),*d=mk(),*e=mk(),*p=mk(),*dv=mk(),*ox=mk(),*oy=mk(),*oz=mk(),*om=mk();float dt=1/96.f;FILE*o=fopen(v[11],"wb");
 int nf=0;for(int st=0;nf<fr;st++){float t=st*dt;
  // forrás: hasábok közti rések / fáklyafej
#pragma omp parallel for
  for(int k=0;k<Z;k++)for(int j=0;j<Y;j++)for(int i=0;i<X;i++){float x=(i-X*.5f)*dx,y=j*dx,z=(k-Z*.5f)*dx,s=0;
    if(torch){float r=sqrtf(x*x+z*z);if(y>.015f&&y<.10f){float R=.066f*(1-.45f*y/.10f)*(.75f+.5f*n1(atan2f(z,x)*1.6f+7+t*3.1f,3));s=r<R?1:0;}}
    else {for(int l=0;l<4;l++){float zl=(-.17f+l*.115f),yl=.04f+(l%2)*.05f+.02f*n1(x*5+l*9,11);float ny=y-yl,nz=z-zl-.02f*sinf(x*6+l);if(ny*ny+nz*nz<.0011f&&fabsf(x)<.74f-.07f*l*(l%2)){float g=n1(x*7.5f+l*31+.9f*sinf(t*1.1f+l),21+l)*.55f+n1(x*17+l*13+t*2.3f,41+l)*.45f;float br=1-powf(fabsf(x)/.78f,4);s=fmaxf(s,g*br>.40f?1.f:0);}}}
    if(s>0){size_t q=I(i,j,k);T[q]+=(1-T[q])*fminf(1,dt*26);V[q]+=dt*2.0f;u[q]+=dt*3.2f*(n1(t*5+x*9,51+k)-.5f);w[q]+=dt*2.4f*(n1(t*5+z*9,71+i)-.5f);}}
  // örvényerősítés
  float h=.5f/dx;
#pragma omp parallel for
  for(int k=1;k<Z-1;k++)for(int j=1;j<Y-1;j++)for(int i=1;i<X-1;i++){size_t q=I(i,j,k);size_t S=X,L=(size_t)X*Y;ox[q]=h*(w[q+S]-w[q-S]-V[q+L]+V[q-L]);oy[q]=h*(u[q+L]-u[q-L]-w[q+1]+w[q-1]);oz[q]=h*(V[q+1]-V[q-1]-u[q+S]+u[q-S]);om[q]=sqrtf(ox[q]*ox[q]+oy[q]*oy[q]+oz[q]*oz[q]);}
#pragma omp parallel for
  for(int k=2;k<Z-2;k++)for(int j=2;j<Y-2;j++)for(int i=2;i<X-2;i++){size_t q=I(i,j,k),S=X,L=(size_t)X*Y;float gx=om[q+1]-om[q-1],gy=om[q+S]-om[q-S],gz=om[q+L]-om[q-L],l=1/(sqrtf(gx*gx+gy*gy+gz*gz)+1e-4f);gx*=l;gy*=l;gz*=l;float m=vc*dx*dt*(T[q]>.02f?1:.25f);u[q]+=m*(gy*oz[q]-gz*oy[q]);V[q]+=m*(gz*ox[q]-gx*oz[q])+dt*bu*T[q];w[q]+=m*(gx*oy[q]-gy*ox[q]);}
  // nyomás
#pragma omp parallel for
  for(int k=1;k<Z-1;k++)for(int j=1;j<Y-1;j++)for(int i=1;i<X-1;i++){size_t q=I(i,j,k),S=X,L=(size_t)X*Y;dv[q]=.5f*dx*(u[q+1]-u[q-1]+V[q+S]-V[q-S]+w[q+L]-w[q-L])-dx*dx*0;}
  for(int it=0;it<44;it++){
   for(int rb=0;rb<2;rb++)
#pragma omp parallel for
   for(int k=1;k<Z-1;k++)for(int j=1;j<Y-1;j++)for(int i=1+((j+k+rb)&1);i<X-1;i+=2){size_t q=I(i,j,k),S=X,L=(size_t)X*Y;float r=(p[q+1]+p[q-1]+p[q+S]+(j==1?p[q]:p[q-S])+p[q+L]+p[q-L]-dv[q])/6;p[q]+=1.72f*(r-p[q]);}}
#pragma omp parallel for
  for(int k=1;k<Z-1;k++)for(int j=1;j<Y-1;j++)for(int i=1;i<X-1;i++){size_t q=I(i,j,k),S=X,L=(size_t)X*Y;float g=.5f/dx;u[q]-=g*(p[q+1]-p[q-1]);V[q]-=g*(p[q+S]-(j==1?p[q]:p[q-S]));w[q]-=g*(p[q+L]-p[q-L]);}
#pragma omp parallel for
  for(int k=0;k<Z;k++)for(int i=0;i<X;i++){V[I(i,0,k)]=0;}
  adv(a,u,u,V,w,dt,0,0);adv(b,V,u,V,w,dt,0,0);adv(d,w,u,V,w,dt,0,0);adv(e,T,u,V,w,dt,1,dv);
  float*q_;q_=u;u=a;a=q_;q_=V;V=b;b=q_;q_=w;w=d;d=q_;q_=T;T=e;e=q_;
#pragma omp parallel for
  for(size_t q=0;q<N;q++){float x=T[q];T[q]=x-dt*hut*(.35f+.65f*(1-x));if(T[q]<0)T[q]=0;}
  if(st>=ele&&(st-ele)%4==0){ // 24 kép/mp; sugárzás összegzése a mélység mentén
   static float im[2000000];
#pragma omp parallel for
   for(int j=0;j<Y;j++)for(int i=0;i<X;i++){float s=0;for(int k=0;k<Z;k++){float x=T[I(i,j,k)];float g=x>.06f?(x-.06f)/.94f:0;s+=g*g*(1.6f-g)*dx;}im[i+X*j]=s;}
   fwrite(im,4,(size_t)X*Y,o);nf++;}
 }fclose(o);return 0;}
