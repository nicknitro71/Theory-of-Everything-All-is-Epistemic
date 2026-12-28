"""Reproducible 3-D multiscale universe prototype with declared subgrid closures."""
from __future__ import annotations
import csv,json,math
from pathlib import Path
import numpy as np
from physics import G_MPC3_MSUN_GYR2,KM_S_TO_MPC_GYR,q5_algebra_audit,su5_hermitian_generators,q5_unitary_step
from fields import evolve_i_field,evolve_oip

def scale_factor(t_gyr,omega_m=.315,omega_l=.685,h0=67.4):
    H0=h0*KM_S_TO_MPC_GYR; x=1.5*H0*math.sqrt(omega_l)*max(t_gyr,1e-5); x0=1.5*H0*math.sqrt(omega_l)*13.8
    return (math.sinh(x)/math.sinh(x0))**(2/3)

def cosmic_age_at_z(z,omega_m=.315,omega_l=.685,h0=67.4):
    H0=h0*KM_S_TO_MPC_GYR
    return 2/(3*H0*math.sqrt(omega_l))*math.asinh(math.sqrt(omega_l/omega_m)/(1+z)**1.5)

def initialise(cfg):
    rng=np.random.default_rng(cfg['seed']); n=cfg['n_gas']+cfg['n_stars_initial']+cfg['n_black_holes']; box=cfg['box_mpc']
    pos=rng.uniform(0,box,(n,3)); vel=rng.normal(0,.0004,(n,3)); centers=rng.uniform(.15*box,.85*box,(5,3))
    for i in range(cfg['n_gas']): pos[i]=(centers[i%5]+rng.normal(0,.35,3))%box
    kind=np.array(['gas']*cfg['n_gas']+['star']*cfg['n_stars_initial']+['bh']*cfg['n_black_holes'],dtype='U8')
    mass=np.array([cfg['gas_mass_msun']]*cfg['n_gas']+[cfg['star_mass_msun']]*cfg['n_stars_initial']+[cfg['bh_seed_mass_msun']]*cfg['n_black_holes'],float)
    a0=1/(1+cfg['initial_redshift']); H0=cfg['h0_km_s_mpc']*KM_S_TO_MPC_GYR; vel+=H0/a0*(pos-np.mean(pos,axis=0))
    return rng,pos,vel,mass,kind

def acceleration(pos,mass,cfg,time_gyr):
    n=len(mass); box=cfg['box_mpc']; acc=np.zeros_like(pos); eps2=cfg['softening_mpc']**2
    for i in range(n):
        dr=pos[i]-pos; dr-=box*np.rint(dr/box); r2=np.sum(dr*dr,axis=1)+eps2
        invr3=r2**-1.5; invr3[i]=0
        acc[i]=-G_MPC3_MSUN_GYR2*np.sum((mass*invr3)[:,None]*dr,axis=0)
    H0=cfg['h0_km_s_mpc']*KM_S_TO_MPC_GYR
    acc+=cfg['omega_lambda']*H0**2*pos
    return acc

def local_density(pos,mass,cfg):
    box=cfg['box_mpc']; h=max(cfg['softening_mpc']*5,.12)
    dr=pos[:,None,:]-pos[None,:,:]; dr-=box*np.rint(dr/box); r2=np.sum(dr*dr,axis=2)
    return (np.exp(-.5*r2/(h*h))/((2*np.pi)**1.5*h**3))@mass

def run(cfg,outdir,live=False):
    out=Path(outdir); out.mkdir(parents=True,exist_ok=True)
    rng,pos,vel,mass,kind=initialise(cfg); dt=cfg['dt_gyr']; t0=cosmic_age_at_z(cfg['initial_redshift'],cfg['omega_m'],cfg['omega_lambda'],cfg['h0_km_s_mpc'])
    nsteps=int(math.ceil(max(0,cfg['end_time_gyr']-t0)/dt)); box=cfg['box_mpc']; gn=12
    phi=rng.normal(0,1e-3,(gn,)*3); phid=np.zeros_like(phi); oq=rng.normal(0,cfg.get('oip_seed_amplitude',1e-5),(gn,)*3); oq-=oq.mean(); oqd=np.zeros_like(phi)
    rho=np.eye(5,dtype=complex)/5; T=su5_hermitian_generators(); H=sum((.002*(i+1)/24)*T[i] for i in range(24))
    snapshots=[]; diagnostics=[]; sn=0.; made=0; bhgain=0.; plt=None
    if live:
        import matplotlib.pyplot as plt
        plt.ion(); fig=plt.figure(figsize=(8,7)); ax=fig.add_subplot(111,projection='3d')
    for step in range(nsteps+1):
        t=min(t0+step*dt,cfg['end_time_gyr']); hdt=min(dt,max(0,cfg['end_time_gyr']-t)); acc=acceleration(pos,mass,cfg,t)
        if step<nsteps:
            vh=vel+.5*hdt*acc; pos=(pos+hdt*vh)%box; acc2=acceleration(pos,mass,cfg,t+hdt); vel=vh+.5*hdt*acc2
        if cfg.get('i_field_enabled',True): phi,phid=evolve_i_field(phi,phid,hdt,box/gn)
        if cfg.get('oip_enabled',True): oq,oqd=evolve_oip(oq,oqd,hdt,mu=.08,saturation=1,coupling=.05)
        rho=q5_unitary_step(rho,H,hdt)
        if step%cfg['sample_every']==0 or step==nsteps:
            dens=local_density(pos,mass,cfg); gas=np.where(kind=='gas')[0]; bhs=np.where(kind=='bh')[0]; new=0
            for i in gas[dens[gas]>cfg['star_formation_density_msun_mpc3']]:
                if rng.random()<cfg['star_formation_efficiency_per_gyr']*cfg['sample_every']*dt:
                    kind[i]='star'; mass[i]=max(mass[i],cfg['star_mass_msun']); new+=1
            made+=new
            if new:
                sn+=new*cfg['star_mass_msun']*cfg['supernova_energy_km2_s2_per_msun']; gi=np.where(kind=='gas')[0]
                if len(gi): vel[gi]+=rng.normal(0,1e-5*math.sqrt(new),(len(gi),3))
            for b in bhs:
                dr=pos-pos[b]; dr-=box*np.rint(dr/box); near=np.where((kind=='gas')&(np.sum(dr*dr,axis=1)<.18**2))[0]
                take=min(len(near),max(0,int(cfg['bh_accretion_efficiency_per_gyr']*cfg['sample_every']*dt*len(near))))
                if take:
                    ids=near[:take]; dm=float(mass[ids].sum()); mass[b]+=dm; mass[ids]=0; kind[ids]='dead'; bhgain+=dm
            counts={k:int(np.sum(kind==k)) for k in ['gas','star','bh','dead']}
            diag={'time_gyr':t,'scale_factor_LCDM_reference':scale_factor(max(t,1e-5),cfg['omega_m'],cfg['omega_lambda'],cfg['h0_km_s_mpc']),
              'gas_count':counts['gas'],'star_count':counts['star'],'bh_count':counts['bh'],'accreted_tracer_count':counts['dead'],
              'total_mass_msun':float(mass.sum()),'stellar_mass_msun':float(mass[kind=='star'].sum()),'bh_mass_msun':float(mass[kind=='bh'].sum()),
              'i_field_rms':float(np.sqrt(np.mean(phi**2))),'oip_rms':float(np.sqrt(np.mean(oq**2))),
              'q5_trace':float(np.trace(rho).real),'q5_purity':float(np.trace(rho@rho).real),
              'q5_hermiticity_error':float(np.max(np.abs(rho-rho.conj().T))),'supernova_feedback_proxy':sn}
            diagnostics.append(diag)
            for i in range(len(pos)):
                if kind[i] in ('gas','star','bh'): snapshots.append({'time_gyr':t,'id':i,'kind':kind[i],'x_mpc':pos[i,0],'y_mpc':pos[i,1],'z_mpc':pos[i,2],'mass_msun':mass[i]})
            if live:
                ax.clear()
                for typ,mk in [('gas','.'),('star','*'),('bh','X')]:
                    ids=np.where(kind==typ)[0]
                    if len(ids): ax.scatter(pos[ids,0],pos[ids,1],pos[ids,2],s=8 if typ=='gas' else 18,marker=mk,label=typ)
                ax.set(xlim=(0,box),ylim=(0,box),zlim=(0,box),title=f'Universe prototype | t={t:.2f} Gyr'); ax.set_xlabel('x [Mpc]'); ax.set_ylabel('y [Mpc]'); ax.set_zlabel('z [Mpc]'); ax.legend(); plt.pause(.001)
    with (out/'snapshots.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(snapshots[0])); w.writeheader(); w.writerows(snapshots)
    with (out/'diagnostics.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(diagnostics[0])); w.writeheader(); w.writerows(diagnostics)
    initial=float(initialise(cfg)[3].sum()); final=float(mass.sum())
    summary={'config':cfg,'steps':nsteps,'samples':len(diagnostics),'cosmic_start_time_gyr':t0,'final_time_gyr':diagnostics[-1]['time_gyr'],
      'created_star_tracers':made,'black_hole_accreted_mass_msun':bhgain,'initial_mass_msun':initial,'final_mass_msun':final,
      'mass_conservation_error_fraction':abs(final-initial)/initial,'q5_algebra_audit':q5_algebra_audit(),
      'q5_final_trace':diagnostics[-1]['q5_trace'],'q5_final_purity':diagnostics[-1]['q5_purity'],
      'scientific_status':'software demonstration of declared approximate model; not a validated TOE cosmology or GR recovery'}
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    try:
        import matplotlib.pyplot as plt
        fig2,axs=plt.subplots(2,2,figsize=(12,8)); tt=[d['time_gyr'] for d in diagnostics]
        axs[0,0].plot(tt,[d['scale_factor_LCDM_reference'] for d in diagnostics]); axs[0,0].set_title('Flat matter+Lambda reference a(t)')
        axs[0,1].plot(tt,[d['gas_count'] for d in diagnostics],label='gas'); axs[0,1].plot(tt,[d['star_count'] for d in diagnostics],label='stars'); axs[0,1].legend()
        axs[1,0].plot(tt,[d['total_mass_msun'] for d in diagnostics]); axs[1,0].set_title('Total tracked mass')
        axs[1,1].plot(tt,[d['i_field_rms'] for d in diagnostics],label='I-field'); axs[1,1].plot(tt,[d['oip_rms'] for d in diagnostics],label='OIP'); axs[1,1].legend()
        fig2.tight_layout(); fig2.savefig(out/'universe_evolution.png',dpi=160); plt.close(fig2)
    except ImportError: pass
    if live: plt.ioff(); plt.show()
    return summary,diagnostics
