"""Regression tests for the agreed 24-glyph experimental type model."""
from pathlib import Path
import unittest
from rune_type_audit import accepted, audit, load_atlas


class TypeAuditTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        atlas = Path(__file__).with_name('render_futhark_atlas.py')
        cls.result = audit(*load_atlas(atlas if atlas.exists() else None))
        cls.runes = cls.result['runes']

    def test_local_overlap_is_not_persistent_provenance(self):
        self.assertTrue(accepted('adb', 'local_overlap'))
        self.assertFalse(accepted('adb', 'persistent_source'))
        self.assertTrue(accepted('db', 'persistent_source'))

    def test_reviewed_rune_counts(self):
        self.assertEqual(len(self.runes), 24)
        self.assertEqual(len(self.result['motifs']), 14)
        self.assertEqual(sum(m['count'] for m in self.result['motifs']), 28)
        self.assertEqual({k:len(v['unchanged']) for k,v in self.result['rules'].items()},
                         {'join':24,'same_color':13,'local_overlap':16,'persistent_source':16})

    def test_port_bundles(self):
        self.assertEqual(self.runes['Algiz']['outputs'], ['AB','A','B'])
        self.assertEqual(self.runes['Tiwaz']['inputs'], ['C','A','C'])
        self.assertEqual(self.runes['Tiwaz']['outputs'], ['AC'])
        self.assertEqual(self.runes['Tiwaz']['output_nodes'], [9])
        self.assertEqual(self.runes['Tiwaz']['lane_matrix'], [[0,1,0],[1,0,1]])

    def test_source_restrictions_change_semantics(self):
        self.assertEqual(self.runes['Algiz']['matrices']['persistent_source'], [[1],[1],[0]])
        self.assertEqual(self.runes['Sowilo']['matrices']['persistent_source'], [[0]])
        self.assertEqual(self.runes['Kenaz']['lane_matrix'], [[0,1]])
        self.assertEqual(self.runes['Perthro']['lane_matrix'],
                         [[1,0,0,0],[0,0,1,0],[0,1,0,1],[0,0,1,0]])
        self.assertEqual(self.runes['Eihwaz']['lane_matrix'], [[0,1,0],[1,0,0],[0,0,1]])

    def test_source_separation(self):
        for r in self.runes.values():
            for i, (_, s) in enumerate(r['lane_inputs']):
                for j, (_, t) in enumerate(r['lane_outputs']):
                    if s != t:
                        self.assertEqual(r['lane_matrix'][j][i], 0)
        self.assertTrue(all(r['matrices']['local_overlap'] == r['matrices']['persistent_source']
                            for r in self.runes.values()))

    def test_composition_counts(self):
        self.assertEqual({k:len(v) for k,v in self.result['compositions'].items()},
                         {'arity_only':216,'exact_ordered':60,
                          'exact_with_permutation':62,'local_overlap':124})


if __name__ == '__main__':
    unittest.main()
