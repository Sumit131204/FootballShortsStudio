"""Original, nonmusical stadium effects. Cue positions are video frame numbers."""
from pathlib import Path
import numpy as np
import wave

RATE=48000

def build_mix():
    rng=np.random.default_rng(120)
    mix=np.zeros((RATE*10,2))
    def noise(n,width):
        return np.convolve(rng.standard_normal(n),np.ones(width)/np.sqrt(width),'same')
    def add(frame,samples,pan=0):
        start=frame*1600
        clip=samples[:len(mix)-start]
        mix[start:start+len(clip)]+=clip[:,None]*np.sqrt([1-pan,1+pan])
    def seconds(length):
        return np.arange(round(length*RATE))/RATE
    def impact(frame,power,pan):
        t=seconds(.24)
        body=np.sin(2*np.pi*(116*t+4*(1-np.exp(-45*t))))
        add(frame,power*(body*np.exp(-25*t)+noise(len(t),6)*np.exp(-65*t)*.55),pan)
    t=seconds(10)
    crowd=np.interp(t*30,[0,55,110,122,123,130,138,190,201,202,210,216,240,251,291,300],
                    [.036,.029,.049,.03,0,0,.015,.011,.009,0,0,.095,.07,.13,.082,0])
    for pan in [-.8,.8]:
        bed=noise(len(t),25)-.4*noise(len(t),70)
        add(0,crowd*bed*(.85+.14*np.sin(12*t+pan)),pan)
    for i,f in enumerate(range(61,122,8)):
        impact(f,.16+.012*i,(-1)**i*.24)
    # Rubber squeal rises, then slides down into the toe strike.
    t=seconds(.46)
    freq=np.interp(t,[0,.07,.14,.46],[480,1580,1380,280])
    add(124,.24*np.sin(2*np.pi*np.cumsum(freq)/RATE)*np.sin(np.pi*t/.46)**.5,-.2)
    impact(138,.78,.25)
    impact(148,.48,-.35)
    t=seconds(1.5)
    add(166,.021*noise(len(t),38)*np.exp(-t)*(1+.55*np.sin(58*t)),.45)
    impact(191,.25,-.55)
    for f in [211,212,214,217]:
        t=seconds(.13)
        add(f,.17*noise(len(t),4)*np.exp(-32*t),.6)
    impact(211,.3,.6)
    # Mass applause and distant crowd whistles.
    for _ in range(145):
        t=seconds(.065)
        add(int(rng.integers(214,299)),.105*noise(len(t),3)*np.exp(-87*t),rng.uniform(-1,1))
    for f in [219,242,249,272]:
        t=seconds(.62)
        freq=rng.uniform(1350,2200)+260*np.sin(6*t)+22*np.sin(94*t)
        add(f,.049*np.sin(2*np.pi*np.cumsum(freq)/RATE)*np.sin(np.pi*t/.62),rng.uniform(-.9,.9))
    mix[-4800:]*=np.linspace(1,0,4800)[:,None]
    target=Path(__file__).parent/'audio'/'penalty.wav'
    target.parent.mkdir(exist_ok=True)
    with wave.open(str(target),'wb') as wav:
        wav.setparams((2,2,RATE,0,'NONE','NONE'))
        wav.writeframes((mix*28000/np.max(np.abs(mix))).astype('<i2').tobytes())
    return target

if __name__=='__main__':
    build_mix()
