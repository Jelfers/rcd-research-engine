#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
int pos_of(int64_t v){return v==1?0:(v==4?1:2);}
int main(){
 for(int mode=0;mode<3;mode++){
  int64_t counts[3]={0,0,0}; __int128 Dnet=0; int64_t steps=0;
  for(int64_t n=1;n<=1000000;n++){
    int64_t cur=n; int64_t e=0;
    // phase always from first entry
    int64_t c2=n; int64_t ee=0; while(!(c2==1||c2==2||c2==4)){ c2=(c2&1)?3*c2+1:c2/2; ee++; }
    int q=(pos_of(c2)-ee)%3; if(q<0)q+=3; counts[q]++;
    // boundary steps
    cur=n;
    if(mode==0){ // first entry
      while(!(cur==1||cur==2||cur==4)){ int64_t nx=(cur&1)?3*cur+1:cur/2; Dnet+=nx-cur; cur=nx; steps++; }
    } else if(mode==1){ // arrival at 4
      while(cur!=4){ int64_t nx=(cur&1)?3*cur+1:cur/2; Dnet+=nx-cur; cur=nx; steps++; }
    } else { // arrival at 1
      while(cur!=1){ int64_t nx=(cur&1)?3*cur+1:cur/2; Dnet+=nx-cur; cur=nx; steps++; }
    }
  }
  printf("mode=%d A=%lld B=%lld C=%lld steps=%lld Dnet=%lld\n",mode,(long long)counts[0],(long long)counts[1],(long long)counts[2],(long long)steps,(long long)Dnet);
 }
}
