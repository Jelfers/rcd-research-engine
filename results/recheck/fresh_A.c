// Fresh independent re-implementation for verification (written 2026-12-20 for the A/B recheck).
// Definitions: T(n)=n/2 even, 3n+1 odd. For n in 1..N: e = first click index reaching {1,2,4}
// (e=0 if n already in {1,2,4}); entry value v has position j: 1->0, 4->1, 2->2; q=(j-e) mod 3.
// A,B,C = counts of q=0,1,2. I = A^2+B^2+C^2-AB-BC-CA. D+/D-/net accumulate step differences
// over transient steps only (from n up to first terminal entry). Total steps counted.
#include <stdio.h>
#include <stdlib.h>
typedef long long i64; typedef __int128 i128;
static i64 T(i64 n){ return (n%2==0)? n/2 : 3*n+1; }
static int pos(i64 v){ return v==1?0:(v==4?1:2); }
static void pr128(i128 x){ char b[64]; int i=0,neg=0; if(x<0){neg=1;x=-x;} if(!x)b[i++]='0'; while(x>0){b[i++]='0'+(int)(x%10); x/=10;} if(neg)putchar('-'); while(i>0)putchar(b[--i]); }
int main(int argc,char**argv){
 i64 N=argc>1?atoll(argv[1]):1000000;
 i64 cnt[3]={0,0,0}; i128 Dp=0,Dn=0; i64 steps=0;
 for(i64 n=1;n<=N;n++){
   i64 cur=n, e=0;
   while(!(cur==1||cur==2||cur==4)){ i64 nx=T(cur); i64 d=nx-cur; if(d>0)Dp+=d; else Dn+=d; cur=nx; e++; steps++; }
   int q=(int)((pos(cur)-e)%3); if(q<0)q+=3; cnt[q]++;
 }
 i128 I=(i128)cnt[0]*cnt[0]+(i128)cnt[1]*cnt[1]+(i128)cnt[2]*cnt[2]-(i128)cnt[0]*cnt[1]-(i128)cnt[1]*cnt[2]-(i128)cnt[2]*cnt[0];
 printf("N=%lld A=%lld B=%lld C=%lld steps=%lld\n",(long long)N,(long long)cnt[0],(long long)cnt[1],(long long)cnt[2],(long long)steps);
 printf("I="); pr128(I); printf(" D+="); pr128(Dp); printf(" D-="); pr128(Dn); printf(" net="); pr128(Dp+Dn); printf("\n");
 return 0;
}
