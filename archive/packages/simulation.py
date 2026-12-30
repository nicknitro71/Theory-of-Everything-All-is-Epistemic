"""Reproducible 3-D multiscale universe prototype with declared subgrid closures."""
from __future__ import annotations
import csv, json, math
from pathlib import Path
import numpy as np
from physics import G_MPC3_MSUN_GYR2, KM_S_TO_MPC_GYR, q5_algebra_audit, su5_hermitian_generators, q5_unitary_step
from fields import evolve_i_field, evolve_oip


def scale_factor(t_gyr, omega_m=0.315, omega_l=0.685, h0=67.4):
    """Flat matter+Lambda analytic a(t), normalized to a(t0)=1 at t0=13.8 Gyr."""
    H0 = h0 * KM_S_TO_MPC_GYR
    x = 1.5 * H0 * math.sqrt(omega_l) * max(t_gyr, 1e-5)
    x0 = 1.5 * H0 * math.sqrt(omega_l) * 13.8
    return (math.sinh(x)/math.sinh(x0))**(2.0/3.0)


def cosmic_age_at_z(z, omega_m=0.315, omega_l=0.685, h0=67.4):
    H0 = h0 * KM_S_TO_MPC_GYR
    return 2.0/(3.0*H0*math.sqrt(omega_l))*math.asinh(math.sqrt(omega_l/omega_m)/(1.0+z)**1.5)


def initialise(cfg):
    rng = np.random.default_rng(cfg['seed']); n = cfg['n_gas'] + cfg['n_stars_initial'] + cfg['n_black_holes']
    box = cfg['box_mpc']; pos = rng.uniform(0, box, (n,3)); vel = rng.normal(0, 0.0004, (n,3))
    # Seed a few overdensities to permit gravitational structure growth; declared initial condition.
    centers = rng.uniform(0.15*box, 0.85*box, (5,3))
    for i in range(cfg['n_gas']):
        c = centers[i % len(centers)]
        pos[i] = (c + rng.normal(0, 0.35, 3)) % box
    kind = np.array(['gas']*cfg['n_gas'] + ['star']*cfg['n_stars_initial'] + ['bh']*cfg['n_black_holes'], dtype='U8')
    mass = np.array([cfg['gas_mass_msun']]*cfg['n_gas'] + [cfg['star_mass_msun']]*cfg['n_stars_initial'] + [cfg['bh_seed_mass_msun']]*cfg['n_black_holes'], float)
    # Hubble-flow velocities at declared starting epoch (small-box approximation).
    a0 = 1.0/(1.0+cfg['initial_redshift']); H0 = cfg['h0_km_s_mpc']*KM_S_TO_MPC_GYR
    center = np.mean(pos, axis=0); vel += H0/a0 * (pos-center)
    return rng, pos, vel, mass, kind


def acceleration(pos, mass, cfg, time_gyr):
    n = len(mass); box = cfg['box_mpc']; acc = np.zeros_like(pos); eps2 = cfg['softening_mpc']**2
    # Pairwise periodic minimum-image softened gravity.
    for i in range(n):
        dr = pos[i] - pos
        dr -= box*np.rint(dr/box)
        r2 = np.sum(dr*dr, axis=1) + eps2
        invr3 = r2**-1.5; invr3[i] = 0.0
        acc[i] = -G_MPC3_MSUN_GYR2*np.sum((mass*invr3)[:,None]*dr, axis=0)
    H0 = cfg['h0_km_s_mpc']*KM_S_TO_MPC_GYR
    # Lambda acceleration in physical coordinates; homogeneous matter background is not solved here.
    acc += cfg['omega_lambda'] * H0**2 * pos
    return acc


def local_density(pos, mass, cfg):
    # Gaussian kernel density estimate, periodic; O(N^2) and intended for modest N.
    box=cfg['box_mpc']; h=max(cfg['softening_mpc']*5, 0.12)
    dr=pos[:,None,:]-pos[None,:,:]; dr-=box*np.rint(dr/box)
    r2=np.sum(dr*dr,axis=2)
    w=np.exp(-0.5*r2/(h*h))/( (2*np.pi)**1.5*h**3 )
    return w @ mass


def run(cfg, outdir, live=False):
    out=Path(outdir); out.mkdir(parents=True,exist_ok=True)
    rng,pos,vel,mass,kind=initialise(cfg); dt=cfg['dt_gyr']; t_start=cosmic_age_at_z(cfg['initial_redshift'],cfg['omega_m'],cfg['omega_lambda'],cfg['h0_km_s_mpc']); duration=max(0.0,cfg['end_time_gyr']-t_start); nsteps=int(math.ceil(duration/dt)); box=cfg['box_mpc']
    grid_n=12; phi=rng.normal(0,1e-3,(grid_n,)*3); phid=np.zeros_like(phi); oq=rng.normal(0,cfg.get('oip_seed_amplitude',1e-5),(grid_n,)*3); oq-=np.mean(oq); oqd=np.zeros_like(phi)
    q5rho=np.eye(5,dtype=complex)/5; gens=su5_hermitian_generators(); q5H=sum((0.002*(i+1)/24)*gens[i] for i in range(24))
    snapshots=[]; diagnostics=[]; cumulative_sn=0.0; created_stars=0; bh_accreted=0.0
    plt=None; fig=ax=None
    if live:
        import matplotlib.pyplot as plt
        plt.ion(); fig=plt.figure(figsize=(8,7)); ax=fig.add_subplot(111,projection='3d')
    a_init=scale_factor(t_start,cfg['omega_m'],cfg['omega_lambda'],cfg['h0_km_s_mpc'])
    for step in range(nsteps+1):
        t=min(t_start+step*dt,cfg['end_time_gyr']); local_dt=min(dt,max(0.0,cfg['end_time_gyr']-t)); acc=acceleration(pos,mass,cfg,t)
        if step < nsteps:
            vel_half=vel+0.5*local_dt*acc; pos=(pos+local_dt*vel_half)%box
            acc2=acceleration(pos,mass,cfg,t+local_dt); vel=vel_half+0.5*local_dt*acc2
        if cfg.get('i_field_enabled',True): phi,phid=evolve_i_field(phi,phid,local_dt,box/grid_n)
        if cfg.get('oip_enabled',True): oq,oqd=evolve_oip(oq,oqd,local_dt,mu=0.08,saturation=1.0,coupling=0.05)
        q5rho=q5_unitary_step(q5rho,q5H,local_dt)
        if step % cfg['sample_every']==0 or step==nsteps:
            dens=local_density(pos,mass,cfg); gas=np.where(kind=='gas')[0]; stars=np.where(kind=='star')[0]; bhs=np.where(kind=='bh')[0]
            # Subgrid star formation: convert gas tracers to star tracers at a declared density threshold.
            eligible=gas[dens[gas] > cfg['star_formation_density_msun_mpc3']]
            new_count=0
            for i in eligible:
                if rng.random() < cfg['star_formation_efficiency_per_gyr']*cfg['sample_every']*dt:
                    kind[i]='star'; mass[i]=max(mass[i],cfg['star_mass_msun']); new_count+=1
            created_stars+=new_count
            # Delayed feedback proxy: a fraction of formed stellar mass heats nearby gas via velocity kicks.
            if new_count:
                cumulative_sn += new_count*cfg['star_mass_msun']*cfg['supernova_energy_km2_s2_per_msun']
                gi=np.where(kind=='gas')[0]
                if len(gi):
                    vel[gi] += rng.normal(0,1e-5*math.sqrt(new_count), (len(gi),3))
            # Black-hole sink proxy: accrete nearby gas; not GR horizon physics.
            for b in bhs:
                dr=pos-pos[b]; dr-=box*np.rint(dr/box); near=np.where((kind=='gas')&(np.sum(dr*dr,axis=1)<0.18**2))[0]
                take=min(len(near), max(0,int(cfg['bh_accretion_efficiency_per_gyr']*cfg['sample_every']*dt*len(near))))
                if take:
                    ids=near[:take]; dm=float(np.sum(mass[ids])); mass[b]+=dm; mass[ids]=0; kind[ids]='dead'; bh_accreted+=dm
            counts={k:int(np.sum(kind==k)) for k in ['gas','star','bh','dead']}
            # Diagnostics are model diagnostics, not physical observational predictions.
            q5pur=float(np.trace(q5rho@q5rho).real); q5herm=float(np.max(np.abs(q5rho-q5rho.conj().T)))
            diag={'time_gyr':t,'scale_factor_LCDM_reference':scale_factor(max(t,1e-5),cfg['omega_m'],cfg['omega_lambda'],cfg['h0_km_s_mpc']),
                  'gas_count':counts['gas'],'star_count':counts['star'],'bh_count':counts['bh'],'accreted_tracer_count':counts['dead'],
                  'total_mass_msun':float(np.sum(mass)),'stellar_mass_msun':float(np.sum(mass[kind=='star'])),
                  'bh_mass_msun':float(np.sum(mass[kind=='bh'])),'i_field_rms':float(np.sqrt(np.mean(phi**2))),
                  'oip_rms':float(np.sqrt(np.mean(oq**2))),'q5_trace':float(np.trace(q5rho).real),'q5_purity':q5pur,
                  'q5_hermiticity_error':q5herm,'supernova_feedback_proxy':cumulative_sn}
            diagnostics.append(diag)
            for i in range(len(pos)):
                if kind[i] in ('gas','star','bh'):
                    snapshots.append({'time_gyr':t,'id':i,'kind':kind[i],'x_mpc':pos[i,0],'y_mpc':pos[i,1],'z_mpc':pos[i,2],'mass_msun':mass[i]})
            if live:
                ax.clear();
                for typ,marker in [('gas','.'),('star','*'),('bh','X')]:
                    ids=np.where(kind==typ)[0]
                    if len(ids): ax.scatter(pos[ids,0],pos[ids,1],pos[ids,2],s=8 if typ=='gas' else 18,marker=marker,label=typ)
                ax.set(xlim=(0,box),ylim=(0,box),zlim=(0,box),title=f'Universe prototype | t={t:.2f} Gyr | a_LCDM ref={diag["scale_factor_LCDM_reference"]:.3f}')
                ax.set_xlabel('x [Mpc]'); ax.set_ylabel('y [Mpc]'); ax.set_zlabel('z [Mpc]'); ax.legend(loc='upper left'); plt.pause(0.001)
    fields=list(snapshots[0]);
    with (out/'snapshots.csv').open('w',newline='') as f: w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(snapshots)
    with (out/'diagnostics.csv').open('w',newline='') as f: w=csv.DictWriter(f,fieldnames=list(diagnostics[0])); w.writeheader(); w.writerows(diagnostics)
    summary={'config':cfg,'steps':nsteps,'samples':len(diagnostics),'cosmic_start_time_gyr':t_start,'final_time_gyr':diagnostics[-1]['time_gyr'],'created_star_tracers':created_stars,
      'black_hole_accreted_mass_msun':bh_accreted,'initial_mass_msun':float(np.sum(initialise(cfg)[3])),
      'final_mass_msun':float(np.sum(mass)),'mass_conservation_error_fraction':float(abs(np.sum(mass)-np.sum(initialise(cfg)[3]))/np.sum(initialise(cfg)[3])),
      'q5_algebra_audit':q5_algebra_audit(),'q5_final_trace':diagnostics[-1]['q5_trace'],'q5_final_purity':diagnostics[-1]['q5_purity'],
      'scientific_status':'software demonstration of declared approximate model; not a validated TOE cosmology or GR recovery'}
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    # Static diagnostic figure is generated for headless/reproducible review.
    try:
        import matplotlib.pyplot as plt
        fig2, axs = plt.subplots(2,2,figsize=(12,8))
        tt=[d['time_gyr'] for d in diagnostics]
        axs[0,0].plot(tt,[d['scale_factor_LCDM_reference'] for d in diagnostics]); axs[0,0].set_title('Flat matter+Lambda reference a(t)'); axs[0,0].set_xlabel('Cosmic time [Gyr]')
        axs[0,1].plot(tt,[d['gas_count'] for d in diagnostics],label='gas'); axs[0,1].plot(tt,[d['star_count'] for d in diagnostics],label='stars'); axs[0,1].legend(); axs[0,1].set_title('Tracer populations')
        axs[1,0].plot(tt,[d['total_mass_msun'] for d in diagnostics]); axs[1,0].set_title('Total tracked mass'); axs[1,0].set_xlabel('Cosmic time [Gyr]')
        axs[1,1].plot(tt,[d['i_field_rms'] for d in diagnostics],label='I-field RMS'); axs[1,1].plot(tt,[d['oip_rms'] for d in diagnostics],label='OIP RMS'); axs[1,1].legend(); axs[1,1].set_title('Phenomenological sector diagnostics')
        fig2.tight_layout(); fig2.savefig(out/'universe_evolution.png',dpi=160); plt.close(fig2)
    except ImportError:
        pass
    if live: plt.ioff(); plt.show()
    return summary, diagnostics
