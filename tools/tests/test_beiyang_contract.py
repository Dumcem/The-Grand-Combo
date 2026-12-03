from collections import Counter
import hashlib
import json
import unittest

import test_task35_sub_unit as naval
from test_task35_sub_unit import field, fields


class Contract:
    """Execute the Beiyang script subset against an explicit country and port fixture."""

    def __init__(self, scripts, *, pick=0):
        self.scripts = scripts
        self.pick = pick
        self.day = 0
        self.countries = ('QNG', 'ENG', 'GER', 'GCF', 'FRA', 'CHI', 'KMT')
        self.alive = {'QNG', 'ENG', 'GER', 'FRA'}
        self.great = {'ENG', 'GER', 'FRA'}
        self.tech = {'ENG', 'GER', 'FRA'}
        self.hostile = set()
        self.flags = {tag: set() for tag in self.countries}
        self.flags['QNG'].add('self_strengthening_movement')
        self.balance = Counter(QNG=150000)
        self.modifiers = {}
        self.owner = {1569:'QNG', 1616:'QNG', 1617:'QNG', 1:'ENG', 2:'GER', 3:'GCF', 4:'FRA'}
        self.controller = dict(self.owner)
        self.capital = {'QNG':1617, 'ENG':1, 'GER':2, 'GCF':3, 'FRA':4}
        self.ports = {1569,1616,1,2,3,4}
        self.outbox = []
        self.moves = []
        self.ships = []
        self.other = []

    def owned(self, scope):
        return [p for p, tag in self.owner.items() if tag == scope]

    def scopes(self, this, sender):
        return {'THIS':this, 'FROM':sender, **dict(zip(self.countries,self.countries))}

    def matches(self, condition, scope, this, sender):
        key, val = condition
        check = lambda n,s=scope: self.matches(n,s,this,sender)
        target = self.scopes(this,sender)
        if key in target:
            return all(check(n,target[key]) for n in val)
        if key == 'owner':
            return all(check(n,self.owner.get(scope)) for n in val)
        if key in ('OR','NOT'):
            result = any(check(n) for n in val)
            return result if key == 'OR' else not result
        if key == 'any_owned_province':
            return any(all(check(n,p) for n in val) for p in self.owned(scope))
        if key == 'has_country_flag':
            return val in self.flags.get(scope,())
        if key == 'has_country_modifier':
            return self.day <= self.modifiers.get((scope,val),-1)
        if key == 'money':
            return self.balance[scope] >= int(val)
        if key == 'exists':
            return scope in self.alive
        if key == 'tag':
            return scope == val
        if key == 'is_greater_power':
            return scope in self.great
        if key == 'blue_and_brown_water_schools':
            return scope in self.tech
        if key == 'war_with':
            return frozenset((scope,target[val])) in self.hostile
        if key == 'war':
            return any(scope in pair for pair in self.hostile) == (val == 'yes')
        if key == 'is_capital':
            return scope in self.capital.values()
        if key == 'port':
            return scope in self.ports
        if key == 'province_id':
            return scope == int(val)
        if key == 'controlled_by':
            return self.controller.get(scope) == target[val]
        if key == 'civilized':
            return val == 'no'
        raise AssertionError(condition)

    def apply(self, nodes, scope, this, sender=None):
        target = self.scopes(this,sender)
        for key, val in nodes:
            if key in ('random_owned','random_country'):
                scopes = self.owned(scope) if key == 'random_owned' else self.countries
                limits = fields(val,'limit')
                eligible = [s for s in scopes if not limits or
                            all(self.matches(n,s,this,sender) for n in limits[0])]
                if eligible:
                    choice = eligible[self.pick % len(eligible)] if key == 'random_country' else eligible[0]
                    self.apply([n for n in val if n[0]!='limit'],choice,this,sender)
            elif key in target or key == 'owner' or key.isdecimal():
                destination = target[key] if key in target else self.owner[scope] if key == 'owner' else int(key)
                if destination is not None:
                    self.apply(val,destination,this,sender)
            elif key == 'set_country_flag':
                self.flags[scope].add(val)
            elif key == 'clr_country_flag':
                self.flags[scope].discard(val)
            elif key == 'treasury':
                self.balance[scope] += int(val)
                self.moves.append((scope,int(val)))
            elif key == 'country_event':
                event, days = (field(val,'id'),int(field(val,'days'))) if isinstance(val,list) else (val,0)
                self.outbox.append((event,scope,this,self.day+days))
            elif key == 'sub_unit':
                assert field(val,'value') == 'current'
                self.ships.append((self.controller[scope],scope,field(val,'type')))
            elif key == 'add_country_modifier':
                self.modifiers[(scope,field(val,'name'))] = self.day+int(field(val,'duration'))
            elif key in ('naval_base','activate_technology','military_reform','set_variable',
                         'plurality','prestige','relation'):
                self.other.append((scope,key,val))
            elif key not in ('name','ai_chance'):
                raise AssertionError((key,val))

    def modernize(self):
        self.apply(field(self.scripts.decision('China','establish_the_beiyang_fleet'),'effect'),'QNG','QNG')

    def option(self, event, nation, sender=None, index=0):
        opt = fields(self.scripts.event('China',event),'option')[index]
        self.apply(opt,nation,nation,sender)

    def deliver(self, nation='QNG', direct=False):
        event = self.scripts.event('China','99953')
        if direct or all(self.matches(n,nation,nation,None) for n in field(event,'trigger')):
            self.apply(field(event,'immediate'),nation,nation)


class BeiyangContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        naval.ScriptedNavalPaths.setUpClass()
        cls.scripts = naval.ScriptedNavalPaths()

    def fixture(self, **kwargs):
        return Contract(self.scripts,**kwargs)

    def paid(self):
        m=self.fixture()
        m.modernize()
        m.option('99951','ENG','QNG')
        m.day=5
        m.option('99952','QNG','ENG')
        return m

    def test_supplier_draw_and_independent_modernization(self):
        for eligible, pick, expected in ((set(),0,None),({'GER'},0,'GER'),
                                        ({'ENG','GER'},0,'ENG'),({'ENG','GER'},1,'GER'),
                                        ({'GCF'},0,'GCF')):
            with self.subTest(eligible=eligible,pick=pick):
                m=self.fixture(pick=pick)
                m.alive.add('GCF')
                m.great=eligible|{'FRA'}
                m.tech.add('GCF')
                m.modernize()
                self.assertEqual(m.outbox,[('99951',expected,'QNG',0)] if expected else [])
                self.assertIn('beiyang_fleet_established',m.flags['QNG'])
                self.assertIn((1616,'naval_base','3'),m.other)
                self.assertIn(('QNG','activate_technology','alphabetic_flag_signaling'),m.other)
                self.assertTrue(all('beiyang_fleet_established' in m.flags[tag] for tag in ('CHI','KMT')))
                m.modernize()
                self.assertEqual(len(m.outbox), int(expected is not None))
        d=self.scripts.decision('China','establish_the_beiyang_fleet')
        original=[(k,[n for n in v if n[0]!='random_country'] if k=='effect' else v) for k,v in d]
        self.assertEqual(hashlib.sha256(json.dumps(original,separators=(',',':')).encode()).hexdigest(),
                         '4bc85d3923144dd1b7a5ada0be7ac5a9b76faafeb8497eb2c56c7e2c83c3fe0f')
        for change in ('alive','tech','great','war'):
            m=self.fixture()
            if change == 'war':
                m.hostile.add(frozenset(('ENG','QNG')))
            else:
                getattr(m,change).remove('ENG')
            m.modernize()
            self.assertEqual(m.outbox,[('99951','GER','QNG',0)])

    def test_authentic_refusal_and_stale_or_repeated_options(self):
        m=self.fixture()
        m.option('99951','ENG','QNG')
        m.option('99952','QNG','ENG')
        m.option('99953','QNG')
        m.deliver(direct=True)
        self.assertFalse(m.moves or m.outbox or m.ships)
        m.modernize()
        m.option('99951','GER','QNG')
        m.option('99951','ENG')
        m.option('99951','ENG','QNG',1)
        m.option('99951','ENG','QNG',1)
        m.option('99951','ENG','QNG')
        m.option('99952','QNG','ENG')
        self.assertEqual(m.outbox,[('99951','ENG','QNG',0)])
        self.assertEqual([x for x in m.other if x[:2]==('ENG','prestige')],[('ENG','prestige','-10')])
        self.assertEqual(len([x for x in m.other if x[:2]==('ENG','relation')]),1)
        self.assertFalse(m.moves)

    def test_atomic_settlement_and_eligibility_losses(self):
        for case in ('ok','funds','rank','dead_supplier','dead_qing','early_rank','war','retag'):
            with self.subTest(case=case):
                m=self.fixture()
                m.modernize()
                if case=='early_rank':
                    m.great.remove('ENG')
                m.option('99951','ENG','QNG')
                m.option('99951','ENG','QNG')
                self.assertEqual(m.outbox[1:],[] if case=='early_rank' else [('99952','QNG','ENG',5)])
                self.assertFalse(m.moves)
                m.day=5
                if case=='funds':
                    m.balance['QNG']=79999
                elif case=='rank':
                    m.great.remove('ENG')
                elif case=='dead_supplier':
                    m.alive.remove('ENG')
                elif case=='dead_qing':
                    m.alive.remove('QNG')
                elif case=='war':
                    m.hostile.add(frozenset(('ENG','QNG')))
                elif case=='retag':
                    m.flags['FRA']=m.flags['ENG']
                    m.flags['ENG']=set()
                    m.option('99952','QNG','FRA')
                elif case=='ok':
                    m.balance['QNG']=80000
                m.option('99952','QNG','GER')
                m.option('99952','QNG')
                m.option('99952','QNG','ENG')
                m.option('99952','QNG','ENG')
                if case == 'funds':
                    m.balance['QNG'] = 150000
                    m.option('99952','QNG','ENG')
                self.assertEqual(m.moves,[('QNG',-80000),('ENG',50000)] if case=='ok' else [])
                if case=='ok':
                    self.assertEqual((m.balance['QNG'],m.balance['ENG']),(0,50000))

    def test_delivery_timer_preferred_fallback_wait_and_scope(self):
        for mode, port in (('weihaiwei',1569),('occupied',1616),('ceded',1616),('wait',1616),('gone',None)):
            with self.subTest(mode=mode):
                m=self.paid()
                self.assertEqual(m.modifiers[('QNG','beiyang_fleet_under_construction')]-m.day,730)
                for day in (5,734,735):
                    m.day=day
                    m.deliver(direct=True)
                    self.assertFalse(m.ships)
                m.day=736
                if mode=='ceded':
                    m.owner[1569]=m.controller[1569]='ENG'
                if mode in ('occupied','wait'):
                    m.controller[1569]='ENG'
                if mode=='wait':
                    m.controller[1616]='ENG'
                    m.deliver()
                    m.deliver(direct=True)
                    self.assertFalse(m.ships)
                    self.assertEqual(len(m.outbox),2)
                    m.day+=180
                    m.controller[1616]='QNG'
                if mode=='gone':
                    m.alive.remove('QNG')
                m.deliver('ENG',direct=True)
                m.option('99953','QNG')
                self.assertFalse(m.ships)
                m.deliver()
                m.deliver(direct=True)
                self.assertEqual(m.ships,[('QNG',port,'ironclad')]*7 if port else [])
                self.assertEqual(m.moves,[('QNG',-80000),('ENG',50000)])
                self.assertEqual(len(m.outbox),2)

