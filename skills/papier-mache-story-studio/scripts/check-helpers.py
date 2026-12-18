#!/usr/bin/env python3
"""Behavior checks in an isolated temporary project; no providers or media generation."""
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
spec=importlib.util.spec_from_file_location('studio',Path(__file__).with_name('studio_job.py'))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp);brief=root/'brief.pdf';brief.write_bytes(b'%PDF-brief-test')
 package=m.init(root/'existing-project',brief)
 assert (package/'inputs/brief.pdf').read_bytes()==brief.read_bytes()
 try:m.init(root/'existing-project',brief)
 except FileExistsError:pass
 else:raise AssertionError('Overwrite allowed')
 errors,pending=m.check(package);assert not errors and pending
 assert m.check(package,True)[0], 'Empty job claimed ready'
 job=json.loads((package/'production-job.json').read_text())
 job['creative']['asset_method']='whole-body';job['creative']['manual_fitting']=False
 job['timeline']['source_frames']=30
 job['timeline']['protected_action_ranges']=[[10,20]]
 job['timeline']['edits']={'regular':[{'source':[0,15],'output':[0,15]},{'source':[18,30],'output':[15,27]}]}
 (package/'production-job.json').write_text(json.dumps(job))
 assert any('protected action' in x for x in m.check(package)[0])
 job['timeline']['words']=[{'text':'keep','start':0.48,'end':0.65}]
 (package/'production-job.json').write_text(json.dumps(job))
 assert any('spoken word' in x for x in m.check(package)[0])
 job['timeline']['words']=[]
 job['timeline']['edits']={};job['timeline']['protected_action_ranges']=[]
 film=package/'final/candidate.mp4';film.write_bytes(b'contract fixture; not real media')
 digest=m.sha(film)
 job['exports']=[{'version':'regular','file':'final/candidate.mp4','sha256':digest,'frames':30,'duration_seconds':1,'width':1080,'height':1920}]
 evidence=package/'qa/record.json';evidence.write_text('{"scope":"test fixture"}')
 for name in ['browser','visual_self_review','decode_and_format','captions','audio_measurement']:
  job['qa'][name]={'status':'pass','evidence':[{'file':'qa/record.json','sha256':m.sha(evidence)}],'applies_to':{'regular':digest}}
 (package/'production-job.json').write_text(json.dumps(job))
 errors,pending=m.check(package,True);assert not errors,errors
 assert any('human_listening' in x for x in pending), 'Machine check erased pending human review'
 saved=job['qa'].pop('captions')
 (package/'production-job.json').write_text(json.dumps(job))
 assert any('Missing separate QA status' in x for x in m.check(package,True)[0])
 job['qa']['captions']=saved
 (package/'production-job.json').write_text(json.dumps(job))
 film.write_bytes(b'changed bytes');assert any('hash mismatch' in x for x in m.check(package,True)[0])
 job['delivery']['public_release']=True
 (package/'production-job.json').write_text(json.dumps(job))
 assert any('authorization' in x for x in m.check(package)[0])
print('PASS: safe scaffold, no overwrite, optional methods, protected actions, evidence/hash freshness and separate acceptance')
