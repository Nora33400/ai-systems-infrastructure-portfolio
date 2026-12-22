import unittest
import tempfile
from pathlib import Path
from aione_core import Core, CRITERIA, demo

class CoreTests(unittest.TestCase):
    def setUp(self):
        self.c=Core(':memory:'); self.c.register('aione','AIONE Core')
    def tearDown(self): self.c.close()
    def accept(self,k,p='aione'):
        e=self.c.add_evidence(p,k,'synthetic source','test fixture')
        self.c.decide(p,k,'accepted','test reviewer','synthetic',e)
        return e
    def phase(self,p):
        for k in CRITERIA[p]: self.accept(f'{p}.{k}')
    def test_initial(self):
        r=self.c.report('aione'); self.assertEqual(len(r['criteria']),15); self.assertEqual(set(r['criteria'].values()),{'unverified'}); self.assertEqual(r['gate'],'P0_REVIEW')
    def test_p0(self): self.phase('P0'); self.assertEqual(self.c.report('aione')['gate'],'P1_REVIEW')
    def test_p1(self): self.phase('P0'); self.phase('P1'); self.assertEqual(self.c.report('aione')['gate'],'P2_PREPARATION')
    def test_p2_feedback(self):
        self.phase('P0'); self.phase('P1')
        for k in CRITERIA['P2']:
            if k!='feedback': self.accept('P2.'+k)
        self.assertEqual(self.c.report('aione')['gate'],'P2_FEEDBACK_PENDING'); self.accept('P2.feedback'); self.assertEqual(self.c.report('aione')['gate'],'ITERATION_RECORDED')
    def test_later_phase_cannot_skip_p0(self): self.phase('P1'); self.phase('P2'); self.assertEqual(self.c.report('aione')['gate'],'P0_REVIEW')
    def test_revocation(self):
        self.phase('P0'); self.phase('P1'); self.c.decide('aione','P0.security','rejected','reviewer','new concern'); self.assertEqual(self.c.report('aione')['gate'],'P0_REVIEW')
    def test_accept_requires_evidence(self):
        with self.assertRaises(ValueError): self.c.decide('aione','P0.need','accepted','x','x')
    def test_cross_project_evidence(self):
        e=self.accept('P0.need'); self.c.register('other','other')
        with self.assertRaises(ValueError): self.c.decide('other','P0.need','accepted','x','x',e)
    def test_cross_criterion_evidence(self):
        e=self.accept('P0.need')
        with self.assertRaises(ValueError): self.c.decide('aione','P0.security','accepted','x','x',e)
    def test_revision_invalidates(self):
        e=self.accept('P0.need'); self.c.revise('aione','changed')
        self.assertEqual(self.c.report('aione')['criteria']['P0.need'],'unverified')
        with self.assertRaises(ValueError): self.c.decide('aione','P0.need','accepted','x','x',e)
    def test_history_preserved(self):
        self.accept('P0.need'); self.c.revise('aione','changed'); h=self.c.history('aione'); self.assertEqual(len(h['evidence']),1); self.assertEqual(len(h['decisions']),1); self.assertEqual(len(h['revisions']),2)
    def test_invalid_key(self):
        with self.assertRaises(ValueError): self.c.add_evidence('aione','P9.fake','x','x')
    def test_invalid_digest(self):
        with self.assertRaises(ValueError): self.c.add_evidence('aione','P0.need','x','x','bad')
    def test_invalid_project(self):
        with self.assertRaises(ValueError): self.c.register('../bad','bad')
    def test_bounded_text(self):
        with self.assertRaises(ValueError): self.c.add_evidence('aione','P0.need','x','a'*2001)
    def test_external_disabled_even_complete(self):
        for p in CRITERIA: self.phase(p)
        self.assertFalse(self.c.report('aione')['external_actions_enabled'])
    def test_persistence(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'core.db'
            with Core(path) as c: c.register('saved','Saved'); c.revise('saved','changed')
            with Core(path) as c: self.assertEqual(c.report('saved')['revision'],2)
    def test_demo(self): self.assertEqual(demo()['after_mock_p0'],'P1_REVIEW'); self.assertEqual(demo()['after_revision'],'P0_REVIEW')

if __name__=='__main__': unittest.main()
