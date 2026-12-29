"""LDLamp 0.9.0 read-only check. No extraction, script execution or BDS."""
from pathlib import Path
import hashlib,io,json,sys,zipfile
if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
def require(test,msg):
    if not test:raise ValueError(msg)
def read(name,sha):
    b=(root/name).read_bytes()
    require(hashlib.sha256(b).hexdigest()==sha,'SHA256 不符 '+name)
    print('SHA256 OK',name,sha)
    return b
def archive(data):
    z=zipfile.ZipFile(io.BytesIO(data))
    require(z.testzip() is None,'ZIP CRC')
    return z
def decode(code):
    raw,tag=code.rsplit('.',1)
    h=17
    for c in raw:h=(h*31+ord(c))&0xffffffff
    digits='0123456789abcdefghijklmnopqrstuvwxyz'
    hx=''
    while h:hx=digits[h%36]+hx;h//=36
    require(tag==(hx or '0'),'LD6 校验失败')
    magic,w,height,first,*steps=raw.split('.')
    size=int(w)*int(height)
    require(magic=='LD6' and 1<=len(steps)<=256 and size<=32768,'LD6 格式')
    alphabet='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_'
    frame=bytearray(size)
    def apply(s):
        if s=='!':return 0
        k=p=cnt=0
        def number():
            nonlocal k
            value=0
            for shift in range(0,20,5):
                x=alphabet.index(s[k]);k+=1
                value+=(x&31)<<shift
                if x<32:return value
            raise ValueError('变长数错误')
        while k<len(s):
            p+=number();n=number();v=alphabet.index(s[k]);k+=1
            require(n>0 and p+n<=size and v<16,'像素越界')
            frame[p:p+n]=bytes([v])*n;p+=n;cnt+=n
        return cnt
    apply(first);a=bytes(frame);counts=[apply(s) for s in steps]
    require(a==frame and max(counts)<=512,'未闭环或单步超限')
    return counts,[sum(bool(x) for x in a[i:i+512]) for i in range(0,size,512)]
def show(label,d,loads):
    peak=max(d);pair=max(v+d[i-1] for i,v in enumerate(d))
    print(label,'帧数',len(d),'每步范围',min(d),peak,'末转首',d[-1],'相邻两步峰值',pair)
    for lamps in loads:
        need=peak+lamps;sec=pair+2*lamps
        print('  普通灯',lamps,'同刻保守需求',need,'/512，12 tick 两步',sec,'/1024', '预算内' if need<=512 and sec<=1024 else '超预算，建议拆帧或错峰')
    return peak,pair
def main():
    print('本次只读核验 |',root)
    z=archive(read('LD-Lamp-Axis-0.9.0.mcaddon','66c018815db56c44559ef12a4cba5140586dac83b41a9d1101a1e405feeb4dbf'))
    bp,rp=[archive(z.read('LDLamp_'+x+'.mcpack')) for x in ('BP','RP')]
    for pack in (bp,rp):require(json.loads(pack.read('manifest.json'))['header']['version']==[0,9,0],'版本错误')
    s=bp.read('scripts/control.js').decode()
    for rule in ['if(n+used>512)','if(n+recent>1024)','lane!==0&&n+recent+reserve09()>1024','Math.max(0,2*peak-sum)','system.currentTick-t>22','spent08[0]>0)system.run(commit)','signals09.delete(id)','system.currentTick-edge>1','c.interval??20','用刷子选取屏幕','载入所选节目','同步与时间轴','启用矩阵红石上升沿','设置触发间隔']:
        require(rule in s,'控制逻辑或入口变化 '+rule)
    print('静态检查通过：普通灯优先分支、22 tick 记录、两批预留、单刻和秒窗硬上限、外部输入派发、操作入口。')
    lib=json.loads(bp.read('scripts/shows.js').decode().split('=',1)[1])
    require(len(lib)==2,'默认节目数变化')
    for name,code in lib.items():
        d,pages=decode(code)
        print('内置',name,'全黑起始时各页非零点',pages)
        show(name,d,[0,128,320])
    studio=read('LDLamp-Studio.html','f2fc312b3ab4068d5430c7e3f0adf457ac1dcd767f6abbc240d94746516ac62a').decode()
    for text in ('多楼预算','同轮普通灯','均衡首尾并下载','下载安全拆帧工程'):
        require(text in studio,'Studio 入口变化 '+text)
    pack=archive(read('混合照明节目.zip','4948c2ff72129dbb91d4819bdb5c7e1534bce83737d9b70b72b351bb60778186'))
    for folder in ('text128','wave320','text320','orbit320'):
        rows=[decode(pack.read(f'{folder}/Tower-{j}-LD6.txt').decode())[0] for j in range(1,9)]
        require(len(set(map(len,rows)))==1,'分楼长度不一')
        lamps=int(folder[-3:])
        peak,pair=show('附加 '+folder,list(map(sum,zip(*rows))),[lamps])
        require(peak+lamps<=512 and pair+2*lamps<=1024,'优化工程超预算')
    print('以下仅复算 0.9 历史样本，不是本次 BDS 实测。')
    samples=json.loads(read('samples.json','8402b4f8b540f04994e4c93a7865ee79526268f51f44decb0dcb04ba7de09d53'))
    require(len(samples)==16,'历史工况缺失')
    calls=lost=skew=rounds=errors=0
    for key,r in samples.items():
        m=r['n']*r['loops'];num=r['num'];sizes=[64,64,96,96][:num]
        events=r['events'];screen=[e for e in events if e[0]==0]
        lamps=[e for e in events if e[0]!=0]
        require(len(screen)==len(r['frames'])==m and len(lamps)==num*m,'记录数 '+key)
        require(len(r['light'])==(m if num else 0) and all(len(v)==num for v in r['light']),'灯组采样 '+key)
        bad=sum(v!=size*(1-i%2) for i,a in enumerate(r['light']) for v,size in zip(a,sizes))
        calls+=len(lamps);lost+=bad;rounds+=m;errors+=r['errors']
        skew+=sum(len(set(v))!=1 for v in r['frames'])
        ok=sum(e[3]=='ok' for e in screen)
        prev=r['initial']
        for i,row in enumerate(r['frames']):
            require(len(row)==8 and (row[0]-prev[0])%r['n']==int(screen[i][3]=='ok'),'历史帧号异常 '+key)
            prev=row
        require(all(e[3]=='ok' for e in lamps),'灯组拒绝 '+key)
        if num:
            require(all(screen[i][1]-lamps[i*num+j][1]==1 for i in range(m) for j in range(num)),'回调时序 '+key)
            print(key,'灯组未达目标',bad,'/',len(lamps),'大屏推进',ok,'/',m)
        if key.split('-')[0][-1].isdigit():require(ok==m,'优化节目漏切 '+key)
    require((calls,lost,rounds,skew,errors)==(4748,0,1700,0,0),'历史汇总异常')
    print('历史汇总：灯组命令',calls,'未达目标',lost,'大屏发令',rounds,'楼间错帧',skew,'像素错误',errors)
    print('PASS | 文件、预算、历史数据一致。未启动服务器或验证实时行为。')
if __name__=='__main__':
    try:main()
    except Exception as err:
        print('FAIL |',err);sys.exit(1)
