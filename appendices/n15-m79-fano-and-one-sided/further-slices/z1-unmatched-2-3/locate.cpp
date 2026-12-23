#define main pilot_program
#include "pilot.cpp"
#undef main
#include <iostream>
int main(){
 R r{};while(std::cin>>r[0]>>r[1]>>r[2]>>r[3]>>r[4]>>r[5]>>r[6]){
   R out=canon(r,7);std::cout<<topology(out,7);for(int j=0;j<7;j++)std::cout<<' '<<out[j];std::cout<<'\n';
 }
}
