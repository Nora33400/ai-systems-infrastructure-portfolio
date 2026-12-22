"""AIONE Core iteration 01: local project/evidence registry. No action executor."""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import sqlite3
from pathlib import Path
from datetime import datetime, timezone

CRITERIA = {
    'P0': {'need':'Définition du besoin','sources':'Inventaire des sources','alternatives':'Analyse des alternatives','security':'Audit de sécurité','success':'Critères de réussite'},
    'P1': {'architecture':'Architecture documentée','prototype':'Prototype local','functional_tests':'Tests fonctionnels','security_tests':'Tests de sécurité','review':'Revue indépendante'},
    'P2': {'user_need':'Besoin utilisateur confirmé','demo':'Démonstration reproductible','offer':'Offre documentée','permissions':'Autorisations nécessaires','feedback':'Retour utilisateur'},
}
KEYS = {f'{p}.{k}' for p, group in CRITERIA.items() for k in group}

def now(): return datetime.now(timezone.utc).isoformat()
def bounded(value, name, limit=2000):
    if not isinstance(value, str) or not value.strip() or len(value)>limit:
        raise ValueError(f'{name}: texte requis, maximum {limit} caractères')
    return value.strip()
def project_id(value):
    if not isinstance(value,str) or not re.fullmatch(r'[a-z0-9][a-z0-9_-]{0,63}',value):
        raise ValueError('identifiant de projet invalide')
    return value

class Core:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.row_factory = sqlite3.Row
        self.db.execute('PRAGMA foreign_keys=ON')
        self.db.executescript('''
        CREATE TABLE IF NOT EXISTS projects(id TEXT PRIMARY KEY, title TEXT NOT NULL, revision INTEGER NOT NULL DEFAULT 1);
        CREATE TABLE IF NOT EXISTS evidence(id INTEGER PRIMARY KEY, project TEXT NOT NULL REFERENCES projects(id), revision INTEGER NOT NULL, criterion TEXT NOT NULL, source TEXT NOT NULL, note TEXT NOT NULL, digest TEXT, created TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS decisions(id INTEGER PRIMARY KEY, project TEXT NOT NULL REFERENCES projects(id), revision INTEGER NOT NULL, criterion TEXT NOT NULL, outcome TEXT NOT NULL CHECK(outcome IN ('accepted','rejected','unverified')), evidence_id INTEGER REFERENCES evidence(id), reviewer TEXT NOT NULL, rationale TEXT NOT NULL, created TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS revisions(id INTEGER PRIMARY KEY, project TEXT NOT NULL REFERENCES projects(id), revision INTEGER NOT NULL, reason TEXT NOT NULL, created TEXT NOT NULL);
        ''')
    def close(self): self.db.close()
    def __enter__(self): return self
    def __exit__(self,*args): self.close()
    def _project(self,p):
        row=self.db.execute('SELECT * FROM projects WHERE id=?',(project_id(p),)).fetchone()
        if row is None: raise ValueError('projet inconnu')
        return row
    def register(self,p,title):
        with self.db:
            self.db.execute('INSERT INTO projects(id,title) VALUES(?,?)',(project_id(p),bounded(title,'titre',200)))
            self.db.execute('INSERT INTO revisions(project,revision,reason,created) VALUES(?,?,?,?)',(p,1,'Création',now()))
    def revise(self,p,reason):
        reason=bounded(reason,'motif')
        with self.db:
            self.db.execute('BEGIN IMMEDIATE')
            revision=self._project(p)['revision']+1
            self.db.execute('UPDATE projects SET revision=? WHERE id=?',(revision,p))
            self.db.execute('INSERT INTO revisions(project,revision,reason,created) VALUES(?,?,?,?)',(p,revision,reason,now()))
        return revision
    def add_evidence(self,p,criterion,source,note,digest=None):
        if criterion not in KEYS: raise ValueError('critère inconnu')
        source=bounded(source,'source'); note=bounded(note,'note')
        if digest is not None and (not isinstance(digest,str) or not re.fullmatch('[a-f0-9]{64}',digest)):
            raise ValueError('empreinte SHA-256 invalide')
        with self.db:
            self.db.execute('BEGIN IMMEDIATE')
            revision=self._project(p)['revision']
            return self.db.execute('INSERT INTO evidence(project,revision,criterion,source,note,digest,created) VALUES(?,?,?,?,?,?,?)',(p,revision,criterion,source,note,digest,now())).lastrowid
    def decide(self,p,criterion,outcome,reviewer,rationale,evidence_id=None):
        if criterion not in KEYS: raise ValueError('critère inconnu')
        if outcome not in ('accepted','rejected','unverified'): raise ValueError('décision invalide')
        reviewer=bounded(reviewer,'examinateur',200); rationale=bounded(rationale,'motif')
        if outcome=='accepted' and evidence_id is None: raise ValueError('preuve obligatoire')
        with self.db:
            self.db.execute('BEGIN IMMEDIATE')
            revision=self._project(p)['revision']
            if evidence_id is not None:
                if type(evidence_id) is not int: raise ValueError('identifiant de preuve invalide')
                ev=self.db.execute('SELECT * FROM evidence WHERE id=?',(evidence_id,)).fetchone()
                if ev is None or (ev['project'],ev['revision'],ev['criterion'])!=(p,revision,criterion):
                    raise ValueError('preuve hors contexte ou obsolète')
            return self.db.execute('INSERT INTO decisions(project,revision,criterion,outcome,evidence_id,reviewer,rationale,created) VALUES(?,?,?,?,?,?,?,?)',(p,revision,criterion,outcome,evidence_id,reviewer,rationale,now())).lastrowid
    def report(self,p):
        # Single read transaction ensures revision and decisions come from one snapshot.
        with self.db:
            self.db.execute('BEGIN')
            row=self._project(p); revision=row['revision']
            latest={}
            for d in self.db.execute('SELECT * FROM decisions WHERE project=? AND revision=? ORDER BY id',(p,revision)):
                latest[d['criterion']]=dict(d)
        states={k:latest.get(k,{}).get('outcome','unverified') for k in sorted(KEYS)}
        p0=all(states[f'P0.{k}']=='accepted' for k in CRITERIA['P0'])
        p1=all(states[f'P1.{k}']=='accepted' for k in CRITERIA['P1'])
        p2ready=all(states[f'P2.{k}']=='accepted' for k in CRITERIA['P2'] if k!='feedback')
        gate='P0_REVIEW' if not p0 else 'P1_REVIEW' if not p1 else 'P2_PREPARATION' if not p2ready else 'P2_FEEDBACK_PENDING' if states['P2.feedback']!='accepted' else 'ITERATION_RECORDED'
        return {'project':p,'title':row['title'],'revision':revision,'gate':gate,'criteria':states,'latest_decisions':latest,'external_actions_enabled':False,'warning':'Local operator assertions only; no independent identity verification or execution authorization.'}
    def history(self,p):
        self._project(p)
        return {'revisions':[dict(r) for r in self.db.execute('SELECT * FROM revisions WHERE project=? ORDER BY id',(p,))], 'evidence':[dict(r) for r in self.db.execute('SELECT * FROM evidence WHERE project=? ORDER BY id',(p,))], 'decisions':[dict(r) for r in self.db.execute('SELECT * FROM decisions WHERE project=? ORDER BY id',(p,))]}

def demo():
    with Core(':memory:') as c:
        c.register('synthetic','Synthetic demonstration — not real approval')
        initial=c.report('synthetic')
        for k in CRITERIA['P0']:
            key=f'P0.{k}'
            e=c.add_evidence('synthetic',key,'synthetic fixture','Illustration uniquement',hashlib.sha256(key.encode()).hexdigest())
            c.decide('synthetic',key,'accepted','demo operator','synthetic decision',e)
        after=c.report('synthetic')
        c.revise('synthetic','changed context')
        return {'synthetic':True,'initial_gate':initial['gate'],'after_mock_p0':after['gate'],'after_revision':c.report('synthetic')['gate'],'external_actions_enabled':False}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--db',default='aione_core.sqlite3')
    sub=p.add_subparsers(dest='command',required=True)
    r=sub.add_parser('register'); r.add_argument('project'); r.add_argument('title')
    e=sub.add_parser('evidence'); e.add_argument('project'); e.add_argument('criterion',choices=sorted(KEYS)); e.add_argument('source'); e.add_argument('note'); e.add_argument('--sha256')
    d=sub.add_parser('decide'); d.add_argument('project'); d.add_argument('criterion',choices=sorted(KEYS)); d.add_argument('outcome',choices=['accepted','rejected','unverified']); d.add_argument('reviewer'); d.add_argument('rationale'); d.add_argument('--evidence-id',type=int)
    for cmd in ('report','history'):
        s=sub.add_parser(cmd); s.add_argument('project')
    s=sub.add_parser('revise'); s.add_argument('project'); s.add_argument('reason')
    sub.add_parser('demo')
    a=p.parse_args()
    try:
        if a.command=='demo': result=demo()
        else:
            with Core(a.db) as c:
                if a.command=='register': c.register(a.project,a.title); result=c.report(a.project)
                elif a.command=='evidence': result={'evidence_id':c.add_evidence(a.project,a.criterion,a.source,a.note,a.sha256)}
                elif a.command=='decide': result={'decision_id':c.decide(a.project,a.criterion,a.outcome,a.reviewer,a.rationale,a.evidence_id)}
                elif a.command=='revise': result={'revision':c.revise(a.project,a.reason)}
                elif a.command=='history': result=c.history(a.project)
                else: result=c.report(a.project)
        print(json.dumps(result,ensure_ascii=False,indent=2))
    except (ValueError,sqlite3.Error) as exc: p.exit(2,f'Refus: {exc}\n')

if __name__=='__main__': main()
