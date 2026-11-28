"""Experimental color-typed Rune Calculus; no physical incidence is inferred.
Run from anywhere: python universal/rune_type_audit.py [--out file.json].
Reads the live atlas when present; otherwise uses the reviewed analysis snapshot.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import argparse
import ast
import json
from rune_calculus_review import N, LAYERS, AETTS, atoms, split, intersection, analyze

SUPPORT = {'a': frozenset('A'), 'b': frozenset('B'),
           'c': frozenset('C'), 'd': frozenset('AB')}


def load_atlas(path):
    if path is None:
        return LAYERS, AETTS
    names = {node.targets[0].id: ast.literal_eval(node.value)
             for node in ast.parse(path.read_text()).body
             if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)
             and node.targets[0].id in ('LAYERS', 'AETTS')}
    return dict(zip('abcde', (names['LAYERS'][k] for k in
                ('T1', 'T2', 'C16', 'T1+T2', 'extension')))), names['AETTS']


def accepted(word, rule):
    if rule == 'join':
        return True
    if rule == 'same_color':
        return len(set(word)) <= 1
    if rule == 'local_overlap':
        return all(SUPPORT[a] & SUPPORT[b] for a, b in zip(word, word[1:]))
    if rule == 'persistent_source':
        return bool(frozenset.intersection(*(SUPPORT[c] for c in word)))
    raise ValueError(rule)


def audit(layers, aetts):
    owner = {q: c for c, es in layers.items() for q in atoms(es)}
    results = {}
    for aett in aetts:
        for name, strokes in aett.items():
            es = atoms(strokes)
            if any(owner[e] not in SUPPORT for e in es):
                raise ValueError('Unverified color in ' + name)
            pts = {p for e in es for p in e}
            pts |= {p for e, f in combinations(es, 2) if (p := intersection(e, f)) is not None}
            pieces = {q: owner[e] for e in es for q in split(e, pts)}
            inc, out = defaultdict(list), defaultdict(list)
            for (p, q), c in pieces.items():
                if p[1] > q[1]:
                    p, q = q, p
                out[p].append(c)
                inc[q].append(c)
            src = sorted(p for p in pts if not inc[p] and out[p])
            dst = sorted(p for p in pts if inc[p] and not out[p])
            r = analyze(es, owner)
            assert r['sources'] == [list(map(str, p)) for p in src]
            assert r['sinks'] == [list(map(str, p)) for p in dst]
            # A geometric port can have several arms (e.g. Tiwaz).
            # Its proposed type is the union of their source tags.
            tags = lambda arms: frozenset().union(*(SUPPORT[c] for c in arms))
            inputs = [''.join(sorted(tags(out[p]))) for p in src]
            outputs = [''.join(sorted(tags(inc[p]))) for p in dst]
            junctions = [{'point': list(map(str, p)), 'in': sorted(inc[p]), 'out': sorted(out[p])}
                         for p in sorted(pts) if inc[p] and out[p] and
                         not (len(inc[p]) == len(out[p]) == 1 and inc[p] == out[p])]
            matrices = {rule: [[sum(n for w, n in words.items() if accepted(w, rule))
                                for words in row] for row in r['color_paths']]
                        for rule in ('join', 'same_color', 'local_overlap', 'persistent_source')}
            assert matrices['join'] == r['matrix']
            # Direct-sum interpretation of overlap: d carries two independent lanes.
            # A path is counted once for each source that survives its entire word.
            si = [(i, s) for i, p in enumerate(src) for s in sorted(tags(out[p]))]
            so = [(j, s) for j, p in enumerate(dst) for s in sorted(tags(inc[p]))]
            lanes = [[sum(n for w, n in r['color_paths'][j][i].items()
                          if s == t and all(s in SUPPORT[c] for c in w))
                      for i, t in si] for j, s in so]
            for i, (k, t) in enumerate(si):
                for j, (l, s) in enumerate(so):
                    assert s == t or lanes[j][i] == 0
            results[name] = {'inputs': inputs, 'outputs': outputs,
                             'input_arms': [sorted(out[p]) for p in src], 'output_arms': [sorted(inc[p]) for p in dst],
                             'input_nodes': [N.index(p) for p in src], 'output_nodes': [N.index(p) for p in dst],
                             'junctions': junctions, 'matrices': matrices,
                             'lane_inputs': si, 'lane_outputs': so, 'lane_matrix': lanes}
    rules = next(iter(results.values()))['matrices']
    def active(m):
        return all(any(row) for row in m) and all(any(col) for col in zip(*m))
    summary = {k: {'unchanged': [n for n, r in results.items() if r['matrices'][k] == r['matrices']['join']],
                   'all_ports_active': [n for n, r in results.items() if active(r['matrices'][k])],
                   'zero': [n for n, r in results.items() if not any(map(any, r['matrices'][k]))]}
               for k in rules}
    motifs = Counter((tuple(v['in']), tuple(v['out'])) for r in results.values() for v in r['junctions'])
    pairs = [(a, b) for a, b in product(results, repeat=2)
             if len(results[a]['outputs']) == len(results[b]['inputs'])]
    exact = [(a,b) for a,b in pairs if results[a]['outputs'] == results[b]['inputs']]
    reorder = [(a,b) for a,b in pairs if sorted(results[a]['outputs']) == sorted(results[b]['inputs'])]
    overlap = [(a,b) for a,b in pairs if all(set(x) & set(y) for x,y in
               zip(results[a]['outputs'],results[b]['inputs']))]
    return {'runes': results, 'rules': summary,
            'motifs': [{'in': i, 'out': o, 'count': n} for (i,o),n in sorted(motifs.items())],
            'compositions': {'arity_only': pairs, 'exact_ordered': exact,
                             'exact_with_permutation': reorder, 'local_overlap': overlap}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default = Path(__file__).with_name('render_futhark_atlas.py')
    parser.add_argument('--atlas', type=Path, default=default if default.exists() else None)
    parser.add_argument('--out', type=Path, default=Path(__file__).parent/'out'/'rune_type_audit.json')
    args = parser.parse_args()
    result = audit(*load_atlas(args.atlas))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'rules': result['rules'], 'motifs': result['motifs'],
                      'compositions': {k: len(v) for k,v in result['compositions'].items()}}, indent=2))


if __name__ == '__main__':
    main()
