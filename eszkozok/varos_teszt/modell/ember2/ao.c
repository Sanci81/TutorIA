// környezeti takarás csúcsonként: rács-gyorsított sugárkövetés. ao(nv,v,n,nt,t,nm,mv,mn,rays,maxd,out)
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef struct{int*st,*it;int gx,gy,gz;float o[3],c;}G;
static float tri(const float*o,const float*d,const float*a,const float*b,const float*c){float e1[3],e2[3],p[3],q[3],t[3];for(int k=0;k<3;k++){e1[k]=b[k]-a[k];e2[k]=c[k]-a[k];t[k]=o[k]-a[k];}
 p[0]=d[1]*e2[2]-d[2]*e2[1];p[1]=d[2]*e2[0]-d[0]*e2[2];p[2]=d[0]*e2[1]-d[1]*e2[0];float det=e1[0]*p[0]+e1[1]*p[1]+e1[2]*p[2];if(fabsf(det)<1e-12f)return -1;float inv=1/det,u=(t[0]*p[0]+t[1]*p[1]+t[2]*p[2])*inv;if(u<0||u>1)return -1;
 q[0]=t[1]*e1[2]-t[2]*e1[1];q[1]=t[2]*e1[0]-t[0]*e1[2];q[2]=t[0]*e1[1]-t[1]*e1[0];float v=(d[0]*q[0]+d[1]*q[1]+d[2]*q[2])*inv;if(v<0||u+v>1)return -1;return (e2[0]*q[0]+e2[1]*q[1]+e2[2]*q[2])*inv;}
void ao(int nv,const float*v,int nt,const int*t,int nm,const float*mv,const float*mn,int rays,float maxd,float eps,float*out){
 float lo[3]={1e9,1e9,1e9},hi[3]={-1e9,-1e9,-1e9};for(int i=0;i<nv;i++)for(int k=0;k<3;k++){if(v[i*3+k]<lo[k])lo[k]=v[i*3+k];if(v[i*3+k]>hi[k])hi[k]=v[i*3+k];}
 G g;g.c=.02f;for(int k=0;k<3;k++)g.o[k]=lo[k]-.01f;g.gx=(hi[0]-lo[0])/g.c+3;g.gy=(hi[1]-lo[1])/g.c+3;g.gz=(hi[2]-lo[2])/g.c+3;int N=g.gx*g.gy*g.gz;g.st=calloc(N+1,4);
 for(int pass=0;pass<2;pass++){ if(pass){int s=0;for(int i=0;i<=N;i++){int q=g.st[i];g.st[i]=s;s+=q;}g.it=malloc(4*(s+1));}
  int*pos=0;if(pass){pos=malloc(4*(N+1));memcpy(pos,g.st,4*(N+1));}
  for(int i=0;i<nt;i++){int a[3],b[3];for(int k=0;k<3;k++){float l=1e9,h=-1e9;for(int j=0;j<3;j++){float x=v[t[i*3+j]*3+k];if(x<l)l=x;if(x>h)h=x;}a[k]=(l-g.o[k])/g.c;b[k]=(h-g.o[k])/g.c;}
   for(int x=a[0];x<=b[0];x++)for(int y=a[1];y<=b[1];y++)for(int z=a[2];z<=b[2];z++){int c=(z*g.gy+y)*g.gx+x;if(!pass)g.st[c]++;else g.it[pos[c]++]=i;}}
  if(pass)free(pos);}
 for(int i=0;i<nm;i++){const float*p=mv+i*3,*n=mn+i*3;float s=0,w=0;for(int r=0;r<rays;r++){float z=1-2*(r+.5f)/rays,ph=r*2.399963f,q=sqrtf(1-z*z);float d[3]={q*cosf(ph),z,q*sinf(ph)};float dn=d[0]*n[0]+d[1]*n[1]+d[2]*n[2];if(dn<=.05f)continue;w+=dn;float o[3];for(int k=0;k<3;k++)o[k]=p[k]+n[k]*eps+d[k]*eps;
   // DDA
   int c[3],st[3];float tm[3],td[3];int ki=0;for(int k=0;k<3;k++){float x=(o[k]-g.o[k])/g.c;c[k]=(int)floorf(x);int lim=k==0?g.gx:k==1?g.gy:g.gz;if(c[k]<0||c[k]>=lim)ki=1;if(d[k]>1e-9f){st[k]=1;tm[k]=(c[k]+1-x)*g.c/d[k];td[k]=g.c/d[k];}else if(d[k]<-1e-9f){st[k]=-1;tm[k]=(c[k]-x)*g.c/d[k];td[k]=-g.c/d[k];}else{st[k]=0;tm[k]=1e9;td[k]=1e9;}}
   float hit=1e9;float tt=0;while(!ki&&tt<maxd){int ci=(c[2]*g.gy+c[1])*g.gx+c[0];float tn=fminf(tm[0],fminf(tm[1],tm[2]));for(int j=g.st[ci];j<g.st[ci+1];j++){const int*q3=t+g.it[j]*3;float h=tri(o,d,v+q3[0]*3,v+q3[1]*3,v+q3[2]*3);if(h>1e-5f&&h<hit)hit=h;}if(hit<=tn)break;int k=tm[0]<tm[1]?(tm[0]<tm[2]?0:2):(tm[1]<tm[2]?1:2);tt=tm[k];tm[k]+=td[k];c[k]+=st[k];int lim=k==0?g.gx:k==1?g.gy:g.gz;if(c[k]<0||c[k]>=lim)ki=1;}
   float vis=hit<maxd?hit/maxd:1;s+=dn*(vis*vis*.5f+vis*.5f);}
  out[i]=w>0?s/w:1;}
 free(g.st);free(g.it);}
