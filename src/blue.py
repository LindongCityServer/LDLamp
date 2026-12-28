from draw import *
import joint
joint.build()
viewer()
canvas('国标蓝  /  仅竖杆换色','冷银灰   →   炭黑   →   国标蓝   →   冷银灰','08     /     AXIS   0.4',1740)
for i,k in enumerate(['JG-01','JG-02','JG-03']):
 x=73+i*938
 panel(x,264,913,1350,'#d9e2e8')
 tx(x+38,304,k,28,'#175a95',True)
 tx(x+38,362,data[k]['name'],42,ink,True)
 tx(x+38,438,('冷银灰' if i<2 else '炭黑')+'灯臂及横杆    /    '+str(info[k][0])+' m',29,quiet)
 scenes[k]=[(g,c,d,3 if g=='pole' else j,m) for g,c,d,j,m in scenes[k]]
 paste(k,x+26,516,860,1050)
save('blue','原版刷子逐段操作     /     灯臂与横杆仅有冷银灰、炭黑两色     /     4G 圆头固定银灰     ·     模型离线渲染')
