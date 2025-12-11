s=input()
ms=s.strip()
R=s.count('R')
Y=s.count('Y')
G=s.count('G')
if R>=3:
    print('don’t eat, Lite')
elif R>=2 and Y>=2:
    print('don’t eat, Lite')
elif G==0:
    print('don’t eat, Lite')
else:
    print('stay relaxed')