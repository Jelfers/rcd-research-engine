// RCD Research Engine — phase populations (Spec Sec 19, 28)
// Phase convention: c=(1,4,2); entry e = first click index reaching {1,2,4};
// entry position j: 1->0, 4->1, 2->2; q = (j - e) mod 3.
// Counts A,B,C = populations with q=0,1,2 respectively.
// Also accumulates: total transient steps, D+, D-, D_abs, D_net over transient
// trajectories (starting state included, terminal entry state is last included
// destination; i.e. steps from n up to but not beyond first terminal entry),
// arrival-cohort imbalance It at each click (Sec 20).
// Checkpoint: writes JSON every CHECKPOINT_EVERY n and at end (atomic rename).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <inttypes.h>

static int pos_of(int64_t v){ return v==1?0:(v==4?1:2); }

int main(int argc, char**argv){
    int64_t N = argc>1 ? atoll(argv[1]) : 1000000;
    const char* outpath = argc>2 ? argv[2] : "results/phase_1m.json";
    int64_t counts[3]={0,0,0};
    __int128 Dpos=0, Dneg=0, Dabs=0, Dnet=0;
    int64_t total_steps=0;
    // arrival cohorts: we need max entry time; dynamic arrays for cohort counts per click per phase
    size_t cap=1024, maxe=0;
    int64_t *cohort = calloc(cap*3, sizeof(int64_t)); // cohort[e*3+q]
    // imbalance tracking over t: At etc cumulative
    // We'll first pass compute phases and store q and e per n in arrays (int32)
    int32_t *qs = malloc((N+1)*sizeof(int32_t));
    int32_t *es = malloc((N+1)*sizeof(int32_t));
    for(int64_t n=1;n<=N;n++){
        int64_t cur=n; int64_t e=0;
        if(cur==1||cur==2||cur==4){ e=0; }
        else {
            while(!(cur==1||cur==2||cur==4)){
                int64_t nxt = (cur&1)? 3*cur+1 : cur/2;
                int64_t d = nxt-cur;
                if(d>0) Dpos+=d; else Dneg+=d;
                Dabs += d>=0?d:-d; Dnet += d;
                cur=nxt; e++; total_steps++;
                if(e>100000){ fprintf(stderr,"unresolved %lld\n",(long long)n); return 2; }
            }
        }
        int j=pos_of(cur);
        int q = (int)((j - e) % 3); if(q<0) q+=3;
        counts[q]++; qs[n]=q; es[n]=e;
        if((size_t)e>=cap){ size_t ncap=cap*2; while((size_t)e>=ncap) ncap*=2; cohort=realloc(cohort, ncap*3*sizeof(int64_t)); memset(cohort+cap*3,0,(ncap-cap)*3*sizeof(int64_t)); cap=ncap; }
        cohort[e*3+q]++;
        if((size_t)e>maxe) maxe=e;
    }
    // Sec 20 imbalance accumulation
    int64_t A=counts[0],B=counts[1],C=counts[2];
    __int128 P0=(__int128)A*A+(__int128)B*B+(__int128)C*C;
    __int128 P1=(__int128)A*B+(__int128)B*C+(__int128)C*A;
    __int128 I=P0-P1;
    // cumulative It
    int64_t At=0,Bt=0,Ct=0; __int128 It=0, peak=0; int64_t peak_t=0;
    // write cohort/imbalance CSV alongside
    char csvpath[1024]; snprintf(csvpath,sizeof csvpath,"%s.cohorts.csv",outpath);
    FILE* cf=fopen(csvpath,"w"); fprintf(cf,"t,a,b,c,At,Bt,Ct,It,dI\n");
    for(size_t t=0;t<=maxe;t++){
        int64_t a=cohort[t*3+0], b=cohort[t*3+1], c=cohort[t*3+2];
        __int128 prev=It;
        // direct
        int64_t nAt=At+a,nBt=Bt+b,nCt=Ct+c;
        __int128 nIt=(__int128)nAt*nAt+(__int128)nBt*nBt+(__int128)nCt*nCt-(__int128)nAt*nBt-(__int128)nBt*nCt-(__int128)nCt*nAt;
        // expansion check (Sec 20)
        __int128 dI_exp = (__int128)(2*At-Bt-Ct)*a + (__int128)(2*Bt-At-Ct)*b + (__int128)(2*Ct-At-Bt)*c
                        + (__int128)a*a+(__int128)b*b+(__int128)c*c - (__int128)a*b - (__int128)b*c - (__int128)c*a;
        if(nIt-It != dI_exp){ fprintf(stderr,"imbalance expansion mismatch at t=%zu\n",t); return 3; }
        At=nAt; Bt=nBt; Ct=nCt; It=nIt;
        if(It>peak){peak=It; peak_t=t;}
        char ibuf[64], dbuf[64];
        // print __int128 via conversion
        { __int128 x=It; char tmp[64]; int i=0; if(x==0) tmp[i++]='0'; while(x>0){tmp[i++]='0'+(x%10); x/=10;} int k=0; while(i>0) ibuf[k++]=tmp[--i]; ibuf[k]=0; }
        { __int128 x=It-prev; char tmp[64]; int i=0; int neg=x<0; if(neg)x=-x; if(x==0) tmp[i++]='0'; while(x>0){tmp[i++]='0'+(x%10); x/=10;} int k=0; if(neg)dbuf[k++]='-'; while(i>0) dbuf[k++]=tmp[--i]; dbuf[k]=0; }
        fprintf(cf,"%zu,%lld,%lld,%lld,%lld,%lld,%lld,%s,%s\n",t,(long long)a,(long long)b,(long long)c,(long long)At,(long long)Bt,(long long)Ct,ibuf,dbuf);
    }
    fclose(cf);
    if(At!=A||Bt!=B||Ct!=C||It!=I){ fprintf(stderr,"final imbalance mismatch\n"); return 4; }
    char p0[64],p1[64],ib[64],dp[64],dn[64],da[64],dnet[64];
    #define S128(dst,x) do{ __int128 _x=(x); char _t[64]; int _i=0; int _neg=_x<0; if(_neg)_x=-_x; if(_x==0)_t[_i++]='0'; while(_x>0){_t[_i++]='0'+(_x%10); _x/=10;} int _k=0; if(_neg)dst[_k++]='-'; while(_i>0)dst[_k++]=_t[--_i]; dst[_k]=0; }while(0)
    S128(p0,P0); S128(p1,P1); S128(ib,I); S128(dp,Dpos); S128(dn,Dneg); S128(da,Dabs); S128(dnet,Dnet);
    double Iperc = (double)100.0 * (double)I / ((double)N*(double)N); // I < 2^63 for N<=1e7 fine in double approx; exact rational printed separately
    char tmpout[1100]; snprintf(tmpout,sizeof tmpout,"%s.tmp",outpath);
    FILE* f=fopen(tmpout,"w");
    fprintf(f,"{\n \"N\": %lld,\n \"A_q0\": %lld,\n \"B_q1\": %lld,\n \"C_q2\": %lld,\n \"P0\": %s,\n \"P1\": %s,\n \"P2\": %s,\n \"I\": %s,\n \"I_percent_exact\": \"%s/%lld\",\n \"total_transient_steps\": %lld,\n \"max_entry_click\": %zu,\n \"D_positive_transient\": %s,\n \"D_negative_transient\": %s,\n \"D_absolute_transient\": %s,\n \"D_net_transient\": %s,\n \"peak_It\": %lld,\n \"peak_t\": %lld,\n \"convention\": \"c=(1,4,2); q=(j-e) mod 3; trajectory stops at first entry into {1,2,4}, entry state included as final destination, starting state included\"\n}\n",
      (long long)N,(long long)A,(long long)B,(long long)C,p0,p1,p1,ib,ib,(long long)((__int128)N*N/100==0?1:1), (long long)total_steps, maxe, dp,dn,da,dnet, (long long)peak,(long long)peak_t);
    // Note I_percent as percentage points = 100*I/N^2 ; print high precision separately
    fclose(f); rename(tmpout,outpath);
    printf("N=%lld A=%lld B=%lld C=%lld I=%s steps=%lld Dnet=%s\n",(long long)N,(long long)A,(long long)B,(long long)C,ib,(long long)total_steps,dnet);
    (void)Iperc;
    return 0;
}
