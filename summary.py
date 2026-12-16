"""Summary table of the RvFTM runs: test accuracy (%) at the best validation epoch, like Table 3 of the paper.
Usage: python3 summary.py [out_dir] [epochs] [seed]"""
import csv, os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
E = sys.argv[2] if len(sys.argv) > 2 else '100'
S = sys.argv[3] if len(sys.argv) > 3 else '1'
DS = 'fmnist plantvillage fruits360 mtile signdigits facemask pavements pets animals6 cub200 carbon brainmri intel6 eurosat malaria crack gtsrb weather ham10000 fer2013'.split()
def rows(f):
    p = os.path.join(OUT, f)
    return list(csv.DictReader(open(p))) if os.path.exists(p) else []
acc = {}
for r in rows('fptm.csv'):
    acc[r['tag']] = (float(r['test_at_best_val']), int(float(r['epoch'])))
for r in rows('tm.csv'):
    acc[r['tag']] = (float(r['test_at_best_val']), int(r['epoch']))
lin = {}
for r in rows('linear.csv'):  # several rows per readout (grid + extension): keep the best validation accuracy
    k = (r['tag'], r['readout'])
    if k not in lin or float(r['val_acc']) > lin[k][0]: lin[k] = (float(r['val_acc']), float(r['test_acc']))
cols = [('FPTM', f'F{E}_{{d}}_raw_s{S}'), ('RvFTM', f'F{E}_{{d}}_res_s{S}'), ('RvFTM-H', f'F{E}_{{d}}_hyb_s{S}'),
        ('TM', f'V{E}_{{d}}_raw_s{S}'), ('TMR', f'V{E}_{{d}}_res_s{S}'), ('TMR2x', f'VD{E}_{{d}}_res_s{S}'),
        ('CoTM', f'C{E}_{{d}}_raw_s{S}'), ('CoTMR', f'C{E}_{{d}}_res_s{S}')]
lcols = [('RidgeS', 'ridge_states'), ('RidgeB', 'ridge_bits'), ('LogRegR', 'logreg_bits')]
print(f"{'dataset':<13}" + ''.join(f'{c:>14}' for c, _ in cols + lcols))
sums = {c: [] for c, _ in cols + lcols}
for d in DS:
    line = f'{d:<13}'
    for c, t in cols:
        v = acc.get(t.format(d=d))
        line += f'{100 * v[0]:>9.2f} e{v[1]:<3}' if v else f"{'-':>14}"
        if v: sums[c].append(100 * v[0])
    for c, rd in lcols:
        v = lin.get((f'L_{d}_s{S}', rd))
        line += f'{100 * v[1]:>14.2f}' if v else f"{'-':>14}"
        if v: sums[c].append(100 * v[1])
    print(line)
print(f"{'mean (n)':<13}" + ''.join(f'{sum(v) / len(v):>9.2f} ({len(v):>2})' if v else f"{'-':>14}" for v in sums.values()))
