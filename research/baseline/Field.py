"""python Field.py 。依赖 numpy，matplotlib。所有数据从固定种子重新生成。"""
from pathlib import Path
import numpy as np
out=Path(__file__).resolve().parent
L=64
scales=[1,2,3,4,5,8,16,32,64]
def shift(x,i,j):return np.roll(x,(i,j),(-2,-1))
def step(z,k):
    # z=exp(i phi)，消去共同旋转。每个节点按邻居数归一化。
    h=shift(z,0,1)+shift(z,0,-1)
    n=h+shift(z,1,0)+shift(z,-1,0)
    if k==8:n+=shift(h,1,0)+shift(h,-1,0)
    return z*np.exp(.8j*(z*n.conj()).imag/k)
def window(a,s):
    # 所有滑动窗口，周期边界，避免分块起点影响。
    if s==L:return a.mean((-1,-2),keepdims=True)
    for ax in (-1,-2):
        b=np.concatenate([a,np.take(a,np.arange(s-1),axis=ax)],axis=ax)
        c=np.cumsum(b,axis=ax)
        a=(np.take(c,np.arange(s-1,s-1+L),axis=ax)-np.concatenate([np.take(a,[0],axis=ax)*0,np.take(c,np.arange(L-1),axis=ax)],axis=ax))/s
    return a
def measure(z):
    # 冻结慢变量，扫描消长相位。半周期后 A、B 交换，eta 不变。
    m=np.zeros((len(z),len(scales)))
    for theta in np.arange(16)*np.pi/16:
        q=.8*(z*np.exp(1j*theta)).imag
        x=np.stack([np.sqrt(1+q),np.sqrt(1-q)])
        for i,s in enumerate(scales):
            a,b=window(x,s)**2
            m[:,i]+=(abs(a-b)/(a+b)).mean((-1,-2))/16
    return m
def mismatch(z,k):
    # 中心16x16内各邻接方向的平均偏离反相程度；用于对照两组各自扰动前后。
    a=z[...,24:40,24:40]
    axis=.5+.25*((a[...,1:,:]*a[...,:-1,:].conj()).real.mean((-2,-1))+(a[...,1:]*a[...,:-1].conj()).real.mean((-2,-1)))
    if k==4:return axis
    diag=.5+.25*((a[...,1:,1:]*a[...,:-1,:-1].conj()).real.mean((-2,-1))+(a[...,1:,:-1]*a[...,:-1,1:].conj()).real.mean((-2,-1)))
    return (axis+diag)/2
def run():
    rng=np.random.default_rng(20261225);R=12
    initial=np.exp(2j*np.pi*rng.random((R,L,L)))
    noise=np.exp(2j*np.pi*rng.random((R,16,16)))
    rows=[];rec=[];frames={}
    for k in [4,8]:
        z=initial.copy()
        for t in range(1001):
            if t in [0,10,100,1000]:
                m=measure(z)
                for i,line in enumerate(m):rows.append([k,i,t,*line])
                print(k,t,m.mean(0).round(6),flush=True)
            if t<=100 or t%10==0:frames[f'{k}_{t}']=np.angle(z[0])
            if t<1000:z=step(z,k)
        # 并行演化未扰动对照与相位重置组，以相同随机相位扰动两个邻域。
        ref=z.copy();z[:,24:40,24:40]=noise
        for t in range(401):
            if t in [0,1,5,10,25,50,100,200,400]:
                a,b=mismatch(ref,k),mismatch(z,k)
                for i in range(R):rec.append([k,i,t,a[i],b[i]])
                if t in [0,400]:print('reset',k,t,a.mean(),b.mean(),flush=True)
            if t<=100 or t%5==0:frames[f'{k}_r{t}']=np.angle(z[0])
            if t<400:z=step(z,k);ref=step(ref,k)
    np.savez_compressed(out/'frames.npz',**frames)
    for name,x,head in [('scales',rows,'neighbors,trial,step,'+','.join('eta'+str(s) for s in scales)),('reset',rec,'neighbors,trial,after,reference,reset')]:
        np.savetxt(out/(name+'.csv'),x,delimiter=',',header=head,comments='')
if __name__=='__main__':run()
