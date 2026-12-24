import unittest
import parallax as p
import panoptic
import test_join


class Runner(unittest.TestCase):
    def setUp(self):
        fixture = test_join.Cast()
        fixture.setUp()
        self.data = fixture.data
        events = [dict(epoch='t', revision='v', ticket='a', node='reader', action=a)
                  for a in ('send','start','finish','ack')]
        events[2].update(passed=True, evidence='read/1')
        events.insert(1, 'seal')
        self.journal = dict(plan={'a':[None,'reader']}, events=events)
        self.data.update(operator='horus.wire', execution=self.journal)

    def review(self, execution=None):
        return p.runner_review('t','v','horus.wire',self.data,execution)

    def test_receipt(self):
        self.assertEqual(self.review()['verdict'], 'PASS')
        self.journal['events'].pop()
        self.assertEqual(self.review()['verdict'], 'HOLD')
        self.assertEqual(self.review()['trajectory'], 'FLOW')
        self.data.pop('execution')
        self.assertEqual(self.review()['causal'], 'HOLD')

    def test_host_precedence(self):
        self.assertEqual(self.review(dict(self.journal, events=[]))['verdict'], 'HOLD')
        self.journal['events'].append('invalidate')
        self.assertEqual(self.review()['verdict'], 'HOLD')

    def test_binding(self):
        self.data['operator'] = 'horus.run_suite'
        self.assertEqual(self.review()['trajectory'], 'OBSERVE')
        self.data['operator'] = 'horus.wire'
        self.journal['events'][-2]['evidence'] = 'other'
        self.assertEqual(self.review()['verdict'], 'HOLD')

    def test_decision(self):
        frame = dict(ticket='t',revision='v',operator='horus.wire')
        choice = dict(ticket='t',decision='accept',evidence='journal')
        self.assertEqual(p.decision_receipt(frame,choice,self.review())['disposition'],choice)
        with self.assertRaises(ValueError):
            p.decision_receipt(frame,dict(choice,ticket='other'),self.review())

    def test_public_surface(self):
        for name in ('Circuit','Epoch','CONTROLLER','ASCEND','CONVERGED','conjunction'):
            self.assertIs(getattr(panoptic,name),getattr(p,name))
