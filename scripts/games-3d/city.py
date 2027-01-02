import sys;sys.path.insert(0,'/tmp/v')
from kit import *
import shutil,os
for n in('cobblestone_street_night','hansaplatz'):
    os.makedirs(PH+n+'4',exist_ok=True);shutil.copy('/tmp/v/ph/'+n+'-4k.hdr',PH+n+'4/'+n+'4.hdr')
    for y in(0,90,180,270):hdrcrop(n+'4',y,8,80,'/tmp/v/tmp/c-%s-%d.jpg'%(n[:3],y),1600,500,1)
