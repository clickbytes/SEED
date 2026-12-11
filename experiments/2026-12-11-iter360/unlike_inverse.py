"""Apply the common-modulus inverse to actual unlike-sign same-J pairs."""
from pathlib import Path

source = Path(__file__).resolve().parents[1] / '2026-12-11-iter354/common_inverse.py'
script = source.read_text()
script = script.replace("signs = pair[0]['signs']\n    left = I['up_rotation'](signs)",
                        "signs = [row['signs'] for row in pair]\n    left = [I['up_rotation'](s) for s in signs]")
script = script.replace('a,left,op)[0,[7,15,8]]','a,left[a],op)[0,[7,15,8]]')
script = script.replace("return I['reconstruct'](pts,left,1)",
                        "runs = [I['reconstruct'](pts[i:i+1],left[i],1) for i in range(2)]\n"
                        "        return tuple(np.concatenate(parts) for parts in zip(*runs))")
script = script.replace('i,left,op)[0]', 'i,left[i],op)[0]')
script = script.replace('p[a],left,a,op,signs)', 'p[a],left[a],a,op,signs[a])')
script = script.replace('p[a:a+1],left,a,op)', 'p[a:a+1],left[a],a,op)')
script = script.replace("p[0]['signs']==p[1]['signs']", "p[0]['signs']!=p[1]['signs']")
script = script.replace("        results.append(dict(frac=frac,",
                        "        down = S['blocks'](p,op)[1]\n"
                        "        rotations = np.tile(np.eye(3,dtype=complex),(2,1,1))\n"
                        "        rotations[:,:2,:2] = np.linalg.svd(down)[0][:,:,::-1]\n"
                        "        moduli = abs(np.array(left).conj().transpose(0,2,1)@rotations)\n"
                        "        moduli_residual = float(np.max(abs(moduli[0]-moduli[1])))\n"
                        "        j_residual = abs(neutrino[0]['jq_quartet_12']-neutrino[1]['jq_quartet_12'])\n"
                        "        exact = bool(exact and moduli_residual<1e-10 and j_residual<1e-10)\n"
                        "        results.append(dict(moduli_residual=moduli_residual,j_residual=j_residual,frac=frac,")
exec(compile(script, str(source), 'exec'), {'__file__':str(source)})
