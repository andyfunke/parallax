import json
from pathlib import Path
import unittest

import parallax as p
import panoptic


class Cast(unittest.TestCase):
    def setUp(self):
        self.data = dict(
            ticket='t', revision='v', root='a',
            plan={'a': dict(children=[], recipient='reader', selected='A',
                            alternatives=['A','B'], bounds={'A':[70,70],'B':[70,70]},
                            probability=[800,900], floor=800, tolerance=0, model=True)},
            receipts=[dict(node='a', revision='v', recipient='reader', action='A',
                           children=[], hit=True, join=True, verified=True, locator='read/1')],
            history=[[True, True, True]] * 2)
        self.epoch = p.Epoch('t', 'v', {'a': (None, 'reader')})

    def finish(self, passed=True):
        for action in ('send','start','finish'):
            kw = dict(evidence='read/1', passed=passed) if action=='finish' else {}
            self.epoch.observe('t','v','a','reader',action,**kw)
            if action == 'send':
                self.epoch.seal()

    def review(self):
        return p.review('t','v',self.data,self.epoch)

    def test_pending_return_and_revocation(self):
        self.finish()
        self.assertEqual(self.review()['verdict'],'HOLD')
        self.epoch.observe('t','v','a','reader','ack')
        self.assertEqual(self.review()['verdict'],'PASS')
        self.epoch.invalidate()
        self.assertEqual(self.review()['verdict'],'HOLD')

    def test_wrong_locator(self):
        self.finish()
        self.epoch.observe('t','v','a','reader','ack')
        self.data['receipts'][0]['locator']='read/2'
        self.assertEqual(self.review()['verdict'],'HOLD')

    def test_veto(self):
        self.finish(False)
        self.epoch.observe('t','v','a','reader','ack')
        self.assertEqual(self.review()['verdict'],'FAIL')

    def test_flow_does_not_grant_credit(self):
        self.finish()
        self.epoch.observe('t','v','a','reader','ack')
        self.data['plan']['a']['bounds']['A']=[40,40]
        r=self.review()
        self.assertEqual((r['trajectory'],r['verdict']),('FLOW','FAIL'))

    def test_stale_or_wrong_plan(self):
        self.finish()
        self.epoch.observe('t','v','a','reader','ack')
        self.assertEqual(p.review('x','v',dict(self.data,ticket='x'),self.epoch)['verdict'],'HOLD')
        self.data['plan']['a']['recipient']=self.data['receipts'][0]['recipient']='other'
        self.assertEqual(self.review()['verdict'],'HOLD')

    def test_original_dag(self):
        data=json.loads(Path(__file__).with_name('replay.json').read_text())
        self.assertEqual(p.cast(data['root'],data['revision'],data['plan'],data['receipts']),data['result'])

    def test_legacy_identity(self):
        for name in panoptic.__all__:
            self.assertIs(getattr(panoptic,name),getattr(p,name))
