// resz be.bin [padló] : 1) lebegő darabok 2) egy síkban fekvő, eltérő színű lapok (villogás)
// be.bin: n db háromszög: 9 float (m) + 1 float szín (0xRRGGBB) + 1 float csoport
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
typedef struct{float v[9],c,g;}T; static T*t;static int n;
static int*uf;static int fi(int a){while(uf[a]!=a){uf[a]=uf[uf[a]];a=uf[a];}return a;}static void un(int a,int b){a=fi(a);b=fi(b);if(a!=b)uf[a<b?b:a]=a<b?a:b;}
typedef struct{uint64_t k;int v;}S;static S*h;static uint64_t hm;static uint64_t hc;
static uint64_t mix(uint64_t x){x^=x>>33;x*=0xff51afd7ed558ccdULL;x^=x>>33;x*=0xc4ceb9fe1a85ec53ULL;x^=x>>33;return x;}
static void hinit(uint64_t c){hm=1;while(hm<c)hm<<=1;h=malloc(hm*sizeof(S));for(uint64_t i=0;i<hm;i++)h[i].v=-1;hm--;hc=0;}
static void grow(){S*o=h;uint64_t m=hm;hinit((m+1)*2);for(uint64_t i=0;i<=m;i++)if(o[i].v>=0){uint64_t j=mix(o[i].k)&hm;while(h[j].v>=0)j=(j+1)&hm;h[j]=o[i];hc++;}free(o);}
static int*hget(uint64_t k,int ins){uint64_t j=mix(k)&hm;while(h[j].v>=0){if(h[j].k==k)return&h[j].v;j=(j+1)&hm;}if(!ins)return 0;if(hc*10>hm*6){grow();return hget(k,1);}h[j].k=k;hc++;return&h[j].v;}
#define K(x,y,z) ((((uint64_t)((x)+1048576))<<42)|(((uint64_t)((y)+1048576))<<21)|((uint64_t)((z)+1048576)))
int main(int ac,char**av){FILE*f=fopen(av[1],"rb");fseek(f,0,2);n=ftell(f)/sizeof(T);rewind(f);t=malloc((size_t)n*sizeof(T));if(fread(t,sizeof(T),n,f)!=(size_t)n)return 1;float pad=ac>2?atof(av[2]):0,VX=ac>3?atof(av[3]):.03f;
 uf=malloc(n*4);for(int i=0;i<n;i++)uf[i]=i;hinit(1<<20);
 for(int i=0;i<n;i++)for(int k=0;k<3;k++){float*p=t[i].v+k*3;int*q=hget(K((int)roundf(p[0]*1000),(int)roundf(p[1]*1000),(int)roundf(p[2]*1000)),1);if(*q<0)*q=i;else un(i,*q);}
 int*comp=malloc(n*4);for(int i=0;i<n;i++)comp[i]=fi(i);free(h);
 // érintkezés: finom rács
 hinit(1<<22);for(int i=0;i<n;i++){float*a=t[i].v,*b=a+3,*c=a+6;float e1=sqrtf((b[0]-a[0])*(b[0]-a[0])+(b[1]-a[1])*(b[1]-a[1])+(b[2]-a[2])*(b[2]-a[2])),e2=sqrtf((c[0]-a[0])*(c[0]-a[0])+(c[1]-a[1])*(c[1]-a[1])+(c[2]-a[2])*(c[2]-a[2]));int n1=(int)ceilf(e1/VX)+1,n2=(int)ceilf(e2/VX)+1;for(int u=0;u<=n1;u++)for(int w=0;w<=n2;w++){float s=(float)u/n1,r=(float)w/n2;if(s+r>1.0001f)break;float x=a[0]+(b[0]-a[0])*s+(c[0]-a[0])*r,y=a[1]+(b[1]-a[1])*s+(c[1]-a[1])*r,z=a[2]+(b[2]-a[2])*s+(c[2]-a[2])*r;int*q=hget(K((int)floorf(x/VX),(int)floorf(y/VX),(int)floorf(z/VX)),1);if(*q<0)*q=i;else un(i,*q);}}
 for(uint64_t j=0;j<=hm;j++)if(h[j].v>=0){uint64_t k=h[j].k;for(int dx=0;dx<2;dx++)for(int dy=-1;dy<2;dy++)for(int dz=-1;dz<2;dz++){if(!dx&&(dy<0||(!dy&&dz<=0)))continue;int*q=hget(k+((int64_t)dx<<42)+((int64_t)dy<<21)+(int64_t)dz,0);if(q)un(h[j].v,*q);}}
 float*mn=malloc(n*12),*mx=malloc(n*12);int*cn=calloc(n,4);for(int i=0;i<n;i++)for(int k=0;k<3;k++){mn[i*3+k]=1e9;mx[i*3+k]=-1e9;}
 for(int i=0;i<n;i++){int r=fi(i);cn[r]++;for(int k=0;k<9;k++){float v=t[i].v[k];if(v<mn[r*3+k%3])mn[r*3+k%3]=v;if(v>mx[r*3+k%3])mx[r*3+k%3]=v;}}
 for(int i=0;i<n;i++)if(cn[i]&&mn[i*3+1]>pad+.06f){float*a=mn+i*3,*b=mx+i*3;printf("LEB %.2f %.2f %.2f  %.2f %.2f %.2f  #%06x %d g%d\n",(a[0]+b[0])/2,a[1],(a[2]+b[2])/2,b[0]-a[0],b[1]-a[1],b[2]-a[2],(int)t[i].c,cn[i],(int)t[i].g);}
 free(h);
 // egy síkban fekvő lapok: a lapot 2 cm-es rácspontokkal mintázzuk a saját síkján
 hinit(1<<20);typedef struct{int a,b;float s,x,y,z,N[3],gap,sr;}P;P*ps=malloc(sizeof(P)*400000);int pn=0;float R=.05f;
 for(int i=0;i<n;i++){float*a=t[i].v,*b=a+3,*c=a+6,u[3],w[3],N[3];for(int k=0;k<3;k++){u[k]=b[k]-a[k];w[k]=c[k]-a[k];}N[0]=u[1]*w[2]-u[2]*w[1];N[1]=u[2]*w[0]-u[0]*w[2];N[2]=u[0]*w[1]-u[1]*w[0];float l=sqrtf(N[0]*N[0]+N[1]*N[1]+N[2]*N[2]);if(l<.004f)continue;for(int k=0;k<3;k++)N[k]/=l;int m=fabsf(N[1])>.7f?1:fabsf(N[0])>fabsf(N[2])?0:2;if(fabsf(N[m])<.999f&&m==1&&fabsf(N[m])<.9f)continue;int p=(m+1)%3,q=(m+2)%3;int d=(int)roundf((N[0]*a[0]+N[1]*a[1]+N[2]*a[2])*N[m]/fabsf(N[m])/.0025f);
  float x0=fminf(a[p],fminf(b[p],c[p])),x1=fmaxf(a[p],fmaxf(b[p],c[p])),y0=fminf(a[q],fminf(b[q],c[q])),y1=fmaxf(a[q],fmaxf(b[q],c[q]));float D=(b[p]-a[p])*(c[q]-a[q])-(b[q]-a[q])*(c[p]-a[p]);if(fabsf(D)<1e-7f)continue;
  for(int ix=(int)ceilf(x0/R);ix*R<=x1;ix++)for(int iy=(int)ceilf(y0/R);iy*R<=y1;iy++){float px=ix*R+.0071f,py=iy*R+.0053f;float s=((px-a[p])*(c[q]-a[q])-(py-a[q])*(c[p]-a[p]))/D,r=((b[p]-a[p])*(py-a[q])-(b[q]-a[q])*(px-a[p]))/D;if(s<0||r<0||s+r>1)continue;uint64_t k=((uint64_t)(d+262144)&0x7ffff)<<45|((uint64_t)(ix+1048576)&0x1fffff)<<24|((uint64_t)(iy+4194304)&0x7fffff)<<1|(N[m]>0);k^=(uint64_t)(m+1)<<62;
   int o=-1;for(int e=-1;e<2&&o<0;e++){int*g=hget(k+((int64_t)e<<45),0);if(g&&*g>=0&&comp[*g]!=comp[i])o=*g;}
   if(o<0){int*g=hget(k,1);if(*g<0)*g=i;continue;}int ca=(int)t[i].c,cb=(int)t[o].c;int df=abs((ca>>16)-(cb>>16))+abs((ca>>8&255)-(cb>>8&255))+abs((ca&255)-(cb&255));if(df<24)continue;
   int A=comp[i],B=comp[o];int z=pn-1;for(int e=0;z>=0&&e<400;z--,e++)if(ps[z].a==A&&ps[z].b==B)break;if(z<0||ps[z].a!=A||ps[z].b!=B){if(pn>=400000)continue;z=pn++;ps[z].a=A;ps[z].b=B;ps[z].s=0;ps[z].sr=0;ps[z].gap=9;for(int e=0;e<3;e++)ps[z].N[e]=N[e];float e[3];e[p]=px;e[q]=py;e[m]=a[m]-(N[p]*(px-a[p])+N[q]*(py-a[q]))/N[m];ps[z].x=e[0];ps[z].y=e[1];ps[z].z=e[2];}{float e[3];e[p]=px;e[q]=py;e[m]=a[m]-(N[p]*(px-a[p])+N[q]*(py-a[q]))/N[m];float*A2=t[o].v,U[3],W[3],M[3];for(int k2=0;k2<3;k2++){U[k2]=A2[3+k2]-A2[k2];W[k2]=A2[6+k2]-A2[k2];}M[0]=U[1]*W[2]-U[2]*W[1];M[1]=U[2]*W[0]-U[0]*W[2];M[2]=U[0]*W[1]-U[1]*W[0];float l2=sqrtf(M[0]*M[0]+M[1]*M[1]+M[2]*M[2]);float gp=fabsf(((e[0]-A2[0])*M[0]+(e[1]-A2[1])*M[1]+(e[2]-A2[2])*M[2])/l2);if(gp>.0021f||(M[0]*N[0]+M[1]*N[1]+M[2]*N[2])/l2<.9995f)continue;
   // takarásban van-e (5 cm-en belül egy test belsejéből nézünk kifelé, vagy fal van előtte)
   int tak=0;if(((ix*7+iy*3)&3)==0||ps[z].s==0){for(int j=0;j<n&&!tak;j++){float*T0=t[j].v;float E1[3],E2[3],H[3],S0[3],Q[3];for(int k2=0;k2<3;k2++){E1[k2]=T0[3+k2]-T0[k2];E2[k2]=T0[6+k2]-T0[k2];}H[0]=N[1]*E2[2]-N[2]*E2[1];H[1]=N[2]*E2[0]-N[0]*E2[2];H[2]=N[0]*E2[1]-N[1]*E2[0];float aa=E1[0]*H[0]+E1[1]*H[1]+E1[2]*H[2];if(fabsf(aa)<1e-9f)continue;float ff=1/aa;for(int k2=0;k2<3;k2++)S0[k2]=e[k2]+N[k2]*.0025f-T0[k2];float uu=ff*(S0[0]*H[0]+S0[1]*H[1]+S0[2]*H[2]);if(uu<0||uu>1)continue;Q[0]=S0[1]*E1[2]-S0[2]*E1[1];Q[1]=S0[2]*E1[0]-S0[0]*E1[2];Q[2]=S0[0]*E1[1]-S0[1]*E1[0];float vv=ff*(N[0]*Q[0]+N[1]*Q[1]+N[2]*Q[2]);if(vv<0||uu+vv>1)continue;float tt=ff*(E2[0]*Q[0]+E2[1]*Q[1]+E2[2]*Q[2]);if(tt>0&&(tt<.06f||(aa<0&&tt<3)))tak=1;}if(!tak)ps[z].sr+=4*R*R;}
   ps[z].s+=R*R;if(gp<ps[z].gap)ps[z].gap=gp;}}}
 for(int i=0;i<pn;i++)if(ps[i].sr>.012f&&!(ps[i].N[1]<-.7f&&ps[i].y<.05f))printf("SIK %.3f  %.2f %.2f %.2f  #%06x #%06x g%d g%d n(%.1f %.1f %.1f) %.1fmm\n",ps[i].sr,ps[i].x,ps[i].y,ps[i].z,(int)t[ps[i].a].c,(int)t[ps[i].b].c,(int)t[ps[i].a].g,(int)t[ps[i].b].g,ps[i].N[0],ps[i].N[1],ps[i].N[2],ps[i].gap*1000);
 return 0;}
