#!/usr/bin/env python3
"""SNS-MOIRE-001 independent, NONCANONICAL angular-spectrum toy link investigation.

Equation-1-inspired two-polarization N-wave ring superposition, not exact
experimental reproduction and not a claim of topological protection.
Needs numpy, scipy, matplotlib. All energy values normalized; no space link budget.
"""
import csv
import json
import math
import os
from pathlib import Path
import numpy as np
from scipy.stats import poisson
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(os.environ.get("SNS_OUTPUT_DIR", str(Path(__file__).resolve().parent)))
ROOT.mkdir(parents=True, exist_ok=True)
N=int(os.environ.get("SNS_GRID_N", "256"))
L=12e-3
DX=L/N
WL=850e-9
X1=(np.arange(N)-N//2)*DX
X,Y=np.meshgrid(X1,X1)
R=np.hypot(X,Y)
# Common hard launch aperture, Gaussian illumination (not equal RMS width).
A0=1.7e-3
WAIST=1.1e-3
LAUNCH=(R<=A0)
ENVELOPE=np.exp(-0.5*(R/WAIST)**2)*LAUNCH
FREQ=1225.0  # cycles / meter; ideal cone angle ~ wavelength * FREQ
BLOCK_Z=0.25  # m
RECV_Z=0.85 # m, distance from source; not an intersatellite demonstration
RX_RADIUS=.80e-3
OBSTACLE_RADIUS=.45e-3
N_PHOTONS=70.0 # hypothetical photons per symbol if total launched energy=1
BG_PHOTONS=.20
THRESHOLD=5  # decide 1 when count >= 5 (same for every design and test)

freq=np.fft.fftfreq(N,d=DX)
fx,fy=np.meshgrid(freq,freq)
# Remove global k*z to avoid huge carrier phase; paraxial-ish exact dispersion.
k=2*np.pi/WL
kz=np.sqrt(np.maximum(0,k*k-(2*np.pi*fx)**2-(2*np.pi*fy)**2))

def propagate(a,z):
    # Frequency-domain propagation with only propagating modes (all represented
    # frequencies here are propagating). Circular FFT grid, sized to prevent wraps.
    return np.fft.ifft2(np.fft.fft2(a)*np.exp(1j*(kz-k)*z))

def ring(n, rotation=0., helical=True):
    ar=np.zeros((2,N,N), dtype=np.complex128)
    # Eq (1) has Gaussian *spots* in angular spectrum. That is equivalent to
    # the shared Gaussian envelope multiplying coherent plane waves here,
    # before the common finite-aperture truncation.
    for j in range(n):
        az=2*np.pi*(j+.5)/n+rotation
        plane=np.exp(2j*np.pi*FREQ*(np.cos(az)*X+np.sin(az)*Y))
        ar[0]+=plane
        ar[1]+=plane*np.exp(1j*(2*np.pi*j/n)) if helical else plane
    return ar*ENVELOPE

def construct(name):
    if name=='gaussian':
        ar=np.zeros((2,N,N),complex);ar[0]=ENVELOPE
    elif name=='bessel24':
        ar=ring(24,helical=False);ar[1]=0
    elif name=='untwisted6':
        ar=ring(6)
    elif name=='moire13':
        ar=ring(6)+ring(6,rotation=np.deg2rad(13.2))
    elif name=='moire28':
        ar=ring(6)+ring(6,rotation=np.deg2rad(27.8))
    else: raise KeyError(name)
    power=np.sum(np.abs(ar)**2)
    return ar /np.sqrt(power)

def total_power(a): return float(np.sum(np.abs(a)**2))
def intensity(a): return np.sum(np.abs(a)**2,axis=0)

def receiver_fraction(a, offset_mm=0.):
    disk=((X-offset_mm*1e-3)**2+Y**2)<=RX_RADIUS**2
    return float(np.sum(intensity(a)[disk]))

def ber(frac):
    # Equal-prior binary OOK with no eavesdropper, no coding; shot-noise only.
    # Source emits N_PHOTONS for 1, none for 0; background independent Poisson.
    return float(.5*(poisson.sf(THRESHOLD-1,BG_PHOTONS) +
                      poisson.cdf(THRESHOLD-1,BG_PHOTONS+N_PHOTONS*frac)))

def textured_stokes_z(a):
    a2=np.abs(a)**2
    return (a2[0]-a2[1])/(a2[0]+a2[1]+1e-9)

names=['gaussian','bessel24','untwisted6','moire13','moire28']
conditions={'clear':None,'center_block':(0.,0.),'offcenter_block':(.75e-3,0.)}
offsets=[0.,.25,.50]
rows=[]
patterns={}
for name in names:
    source=construct(name)
    assert abs(total_power(source)-1)<1e-10
    at_block=np.array([propagate(p,BLOCK_Z) for p in source])
    # Control: free space alone must conserve global optical power.
    assert abs(total_power(at_block)-1)<1e-8
    patterns[name]=(intensity(source),textured_stokes_z(source))
    for cond,center in conditions.items():
        if center is None:
            clipped=at_block
        else:
            ax,ay=center
            occ=(X-ax)**2+(Y-ay)**2<=OBSTACLE_RADIUS**2
            clipped=at_block*(~occ)[None,:,:]
        surviving=total_power(clipped)
        assert surviving<=1+1e-8 and surviving>=-1e-8
        out=np.array([propagate(p,RECV_Z-BLOCK_Z) for p in clipped])
        assert abs(total_power(out)-surviving)<1e-8
        for offset in offsets:
            frac=receiver_fraction(out,offset)
            rows.append({'design':name,'condition':cond,'pointing_offset_mm':offset,
                'source_energy':1.,'surviving_total_energy':surviving,
                'received_energy_fraction':frac,'received_photons_bit1':N_PHOTONS*frac,
                'ber_ook':ber(frac)})

with (ROOT/'results.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)

def lookup(design,cond,offset=0.):
    return next(r for r in rows if r['design']==design and r['condition']==cond and r['pointing_offset_mm']==offset)

# Figure 1: normalized launch-plane intensity and polarization texture.
fig,ax=plt.subplots(2,3,figsize=(10.4,6.0))
for idx,name in enumerate(['gaussian','untwisted6','moire13']):
    ii,ss=patterns[name]
    # For Gaussian no L component hence Stokes is +1 everywhere with light.
    aa=ax[0,idx].imshow(ii/ii.max(),origin='lower',extent=(-6,6,-6,6),cmap='magma',vmin=0,vmax=1)
    ax[0,idx].set_title(name+': normalized intensity')
    ax[0,idx].set_xlim(-2.2,2.2);ax[0,idx].set_ylim(-2.2,2.2)
    ax[1,idx].imshow(ss,origin='lower',extent=(-6,6,-6,6),cmap='coolwarm',vmin=-1,vmax=1)
    ax[1,idx].set_title(name+': normalized Stokes S3')
    ax[1,idx].set_xlim(-2.2,2.2);ax[1,idx].set_ylim(-2.2,2.2)
    for row in range(2):ax[row,idx].set_xlabel('x (mm)');ax[row,idx].set_ylabel('y (mm)')
fig.suptitle('Equation-1-inspired toy fields, not reproduced experimental skyrmion maps',fontsize=11)
fig.tight_layout();fig.savefig(ROOT/'field_patterns.png',dpi=165);plt.close(fig)

# Figure 2: power received at 0 pointing offset, by blocker configuration
fig,ax=plt.subplots(figsize=(9.5,4.4))
x=np.arange(len(names));width=.25
for j,cond in enumerate(conditions):
    vals=[lookup(n,cond)['received_energy_fraction'] for n in names]
    ax.bar(x+(j-1)*width,vals,width,label=cond.replace('_',' '))
ax.set_xticks(x, names);ax.set_ylabel('Received optical energy / launched energy')
ax.set_title('Finite 0.8 mm receiver; common 1.7 mm launch aperture; z = 0.85 m')
ax.legend();fig.tight_layout();fig.savefig(ROOT/'received_energy.png',dpi=165);plt.close(fig)

# Figure 3: analytic toy OOK BER versus pointing offset
fig,ax=plt.subplots(1,2,figsize=(10.5,4.2))
for name in names:
    ax[0].plot(offsets,[lookup(name,'clear',o)['received_energy_fraction'] for o in offsets],marker='o',label=name)
    ax[1].plot(offsets,[lookup(name,'center_block',o)['ber_ook'] for o in offsets],marker='o',label=name)
ax[0].set_title('Clear link; received energy fraction');ax[1].set_title('Center blocker; illustrative OOK BER')
ax[0].set_ylabel('Fraction');ax[1].set_ylabel('Bit error rate')
for a in ax:a.set_xlabel('Receiver pointing offset (mm)');a.grid(alpha=.23)
ax[1].legend(loc='best',fontsize=8)
fig.suptitle('Hypothetical shot-noise receiver (70 launched photons for 1, background 0.2, threshold 5)')
fig.tight_layout();fig.savefig(ROOT/'link_sensitivity.png',dpi=165);plt.close(fig)

summary={
    'experiment':'SNS-MOIRE-001', 'status':'exploratory noncanonical, simulation-first',
    'source':'https://doi.org/10.1038/s41377-026-02533-w',
    'geometry':{'grid':N,'width_m':L,'wavelength_m':WL,'launch_radius_m':A0,'envelope_waist_m':WAIST,
        'ring_spatial_frequency_cycles_per_m':FREQ,'block_at_z_m':BLOCK_Z,'receiver_at_z_m':RECV_Z,
        'receiver_radius_m':RX_RADIUS,'obstacle_radius_m':OBSTACLE_RADIUS},
    'receiver_model':{'modulation':'on-off keying','launched_photons_for_bit1':N_PHOTONS,
        'background_mean_photons':BG_PHOTONS,'decision_threshold_counts':THRESHOLD},
    'clean_zero_offset':{n:{'fraction':lookup(n,'clear')['received_energy_fraction'],
                             'ber':lookup(n,'clear')['ber_ook']} for n in names},
    'center_block_zero_offset':{n:{'fraction':lookup(n,'center_block')['received_energy_fraction'],
                          'ber':lookup(n,'center_block')['ber_ook'],
                          'remaining_total_fraction':lookup(n,'center_block')['surviving_total_energy']} for n in names},
    'comparisons':{'moire13_minus_untwisted_clean_fraction':lookup('moire13','clear')['received_energy_fraction']-lookup('untwisted6','clear')['received_energy_fraction'],
       'moire13_minus_untwisted_block_fraction':lookup('moire13','center_block')['received_energy_fraction']-lookup('untwisted6','center_block')['received_energy_fraction']},
    'limitations':['No experimental replication, topology charge or measured receiver','No finite-aperture optics/laser/electronics power cost','Not a space propagation range','Raw OOK not spatial-mode multiplexed coding','Single parameterization; no sweep or statistical generalization']}
(ROOT/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
