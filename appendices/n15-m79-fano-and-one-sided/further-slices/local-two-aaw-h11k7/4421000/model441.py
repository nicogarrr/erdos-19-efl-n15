from itertools import permutations,product
import json
X=((0,1),(2,3),(4,5),(6,7))
Y=(((1,2),(3,4),(5,6),(0,7)),((1,2),(0,3),(5,6),(4,7)))

def rows():
 for z,M in enumerate(Y):
  for c8,c9 in product(range(8),repeat=2):
   wins=[]
   for x8,x9 in permutations(X,2):
    for y8,y9 in permutations(M,2):
     if len(set((*x8,*y8,c8)))==len(set((*x9,*y9,c9)))==5:wins.append((x8,y8,x9,y9))
   assert wins;yield {'i':64*z+8*c8+c9,'orbit':z,'contacts':(c8,c9),'marks':wins[0],'choices':len(wins)}
if __name__=='__main__':
 for x in rows():print(json.dumps(x,separators=(',',':')))
