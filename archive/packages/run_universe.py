#!/usr/bin/env python3
import argparse,json
from pathlib import Path
from simulation import run
p=argparse.ArgumentParser(description='Run the reproducible 3-D TOE universe research prototype')
p.add_argument('--config',default='config.json'); p.add_argument('--out',default='results'); p.add_argument('--live',action='store_true')
a=p.parse_args(); cfg=json.loads(Path(a.config).read_text()); result,_=run(cfg,a.out,a.live); print(json.dumps(result,indent=2))
