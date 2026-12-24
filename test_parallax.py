import unittest
from itertools import product
from copy import deepcopy
from parallax import cast, trajectory

def case():
    plan = {i:dict(children=c, recipient=i+'-reader', selected='A',
                   alternatives=('A','B'), bounds={'A':(70,70),'B':(70,70)},
                   probability=(800,900), floor=800, tolerance=0, model=True)
            for i,c in [('root',('x','y')), ('x',('z',)), ('y',('z',)), ('z',())]}
    rows = [dict(node=i, revision='v1', recipient=p['recipient'], action='A',
                 children=p['children'], hit=True, join=True, verified=True)
            for i,p in plan.items()]
    return plan,rows

class Oracle(unittest.TestCase):
    def setUp(self):
        self.p,self.r=case()
    def run_case(self):
        return cast('root','v1',self.p,self.r)
    def test_order_shared_and_no_mutation(self):
        self.r.reverse()
        before=deepcopy((self.p,self.r))
        result=self.run_case()
        self.assertEqual(result['verdict'],'PASS')
        self.assertEqual(set(result['trace']),set(self.p))
        self.assertEqual(before,(self.p,self.r))
    def test_same_win_different_regret(self):
        n=self.p['root']
        n.update(probability=(900,900),bounds={'A':(40,40),'B':(70,70)})
        for t,v in [(29,'FAIL'),(30,'PASS')]:
            n['tolerance']=t
            self.assertEqual(self.run_case()['verdict'],v)
        del n['bounds']['B']
        self.assertEqual(self.run_case()['verdict'],'HOLD')
    def test_product(self):
        for hit,join,model,regret,prob in product((True,None,False),repeat=5):
            self.r[-1].update(hit=hit,join=join)
            self.p['z'].update(model=model,
                probability={True:(800,900),None:(799,800),False:(0,799)}[prob],
                bounds={'A':(70,70),'B':{True:(60,70),None:(70,71),False:(71,72)}[regret]})
            flags=(hit,join,model,regret,prob)
            expect='FAIL' if False in flags else 'HOLD' if None in flags else 'PASS'
            self.assertEqual(self.run_case()['verdict'],expect,flags)
    def test_replay_and_omission(self):
        self.r[2]=self.r[1].copy()
        self.assertNotEqual(self.run_case()['verdict'],'PASS')
        self.r.pop(2)
        self.assertEqual(self.run_case()['verdict'],'HOLD')
    def test_binding(self):
        for k,v in [('revision','old'),('recipient','y-reader'),('action','B'),
                    ('verified',False),('children',())]:
            p,r=case()
            r[1][k]=v
            self.assertEqual(cast('root','v1',p,r)['verdict'],'HOLD',k)
    def test_invalidation(self):
        first=self.run_case()
        self.r[1]['join']=False
        second=self.run_case()
        self.assertEqual(second['verdict'],'FAIL')
        self.assertEqual(second['trace']['y'],first['trace']['y'])
        self.assertNotEqual(first['trace']['x'],second['trace']['x'])
        self.r[1]['join']=True
        self.assertEqual(first,self.run_case())
    def test_cycle(self):
        self.p['z']['children']=self.r[-1]['children']=('root',)
        self.assertEqual(self.run_case()['verdict'],'HOLD')
    def test_bounds(self):
        for bad in [(80,0),(0,1001),(True,True)]:
            self.p['x']['probability']=bad
            self.assertEqual(self.run_case()['verdict'],'HOLD')
    def test_trajectory(self):
        # Each tuple is local advance, recipient advance, consumption of previous gain.
        win=(True,True,True)
        miss=(False,False,False)
        for history,alternative,expected in [
            ([win],True,'PROVISIONAL'),([win,win],True,'FLOW'),
            ([win,(True,True,False)],True,'PROVISIONAL'),
            ([miss],True,'OBSERVE'),([miss,miss],False,'OBSERVE'),
            ([miss,miss],True,'TROUGH'),([miss,(None,False,False)],True,'OBSERVE'),
            ([(True,False,False)],True,'TRACE'), ([(False,True,False)],True,'CAPTURE')]:
            self.assertEqual(trajectory(history,alternative),expected)

    def test_checkpoint(self):
        from parallax import checkpoint
        data=dict(ticket='t', revision='v1',root='root',plan=self.p, receipts=self.r,
                  history=[[True,True,True]]*2, alternative=True)
        self.assertEqual(checkpoint('t','v1',data)['verdict'],'PASS')
        self.assertEqual(checkpoint('t','v1',data)['trajectory'],'FLOW')
        for bad in (None,dict(data,ticket='old'),dict(data,revision='old'),
                    dict(data,history=[[True]]),dict(data,plan=None)):
            self.assertEqual(checkpoint('t','v1',bad)['verdict'],'HOLD')
        self.p['root']['alternatives']='AB'
        self.assertEqual(checkpoint('t','v1',data)['verdict'],'HOLD')
