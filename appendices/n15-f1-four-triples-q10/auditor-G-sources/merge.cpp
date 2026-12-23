#define main covermain
#include "audit_cover.cpp"
#undef main
#include <queue>
struct File{ifstream f;Sig row;bool ok;explicit File(char*p):f(p){assert(f);next();}
 void next(){string line;if(!getline(f,line)){assert(f.eof());ok=false;return;}size_t a=7,b;ok=true;assert(line.starts_with("4 10 ")&&(line[5]=='0'||line[5]=='1')&&line[6]==' ');row={};row.z=line[5]-'0';do{b=line.find('.',a);row.s[row.n++]=num(string_view(line).substr(a,b==string::npos?b:b-a));a=b+1;}while(b!=string::npos);}
};
int main(int argc,char**argv){assert(argc==222);vector<File> v;v.reserve(argc-1);for(int i=1;i<argc;i++)v.emplace_back(argv[i]);
 auto greater=[&](int a,int b){return v[b].row<v[a].row;};priority_queue<int,vector<int>,decltype(greater)> pq(greater);for(int i=0;i<int(v.size());i++)if(v[i].ok)pq.push(i);
 Sig last{};array<uint64_t,2> z{};uint64_t raw=0;
 while(!pq.empty()){int i=pq.top();pq.pop();Sig r=v[i].row;raw++;assert(!(r<last));if(r!=last){z[r.z]++;print(r);last=r;}v[i].next();if(v[i].ok)pq.push(i);}
 cerr<<"proposals_across_windows="<<raw<<" z0="<<z[0]<<" z1="<<z[1]<<" unique="<<z[0]+z[1]<<'\n';
}
