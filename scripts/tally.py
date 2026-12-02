import os
# Person-level factor matrix, coded from data/records.jsonl.
# Codes: P = named as preceding or during the episode; B = named as history or
# background (before the period of use, not current); C = named only as a
# consequence of use (not counted). Absent keys = not in any record for that person.
# Tier A = exposures, losses, strains and history (cannot be a symptom of the episode).
# Tier B = sleep loss and undernutrition during the episode (direction unsettled).
import json, collections

PERSONS = {
 'P01': dict(recs=['R01'], nohist='Y', sleep='P', undernut='P'),  # sleep: chatbot output quoted in the complaint describes him barely sleeping for days (para 30); tier B counts during-episode sleep loss however the record frames it
 'P02': dict(recs=['R02','R35'], nohist='Y', prior='P', sleep='P', rel='P', undernut='P'),
 'P03': dict(recs=['R03','R26'], nohist='Y', isol='P', phys='P'),
 'P04': dict(recs=['R04'], nohist='I', job='P', isol='P'),
 'P05': dict(recs=['R05'], nohist='Y', prior='B', sleep='P', othsub='P', bereave='B', job='P', isol='P', phys='P'),
 'P06': dict(recs=['R06'], nohist='N', prior='Y', sleep='P', bereave='P', isol='P', undernut='P'),
 'P07': dict(recs=['R07'], nohist='Partial', prior='Y', sleep='P', bereave='B', phys='B', other='P'),
 'P08': dict(recs=['R08'], nohist='S', sleep='P', isol='P'),
 'P09': dict(recs=['R09'], nohist='N', prior='Y', alcohol='P', rel='P', isol='P'),
 'P10': dict(recs=['R10','R22'], nohist='Y', cannabis='P', alcohol='P', bereave='P', isol='P', other='P'),
 'P11': dict(recs=['R11'], nohist='Y'),
 'P12': dict(recs=['R12'], nohist='N', prior='Y', sleep='P', med='P', bereave='P', isol='P'),
 'P13': dict(recs=['R13'], nohist='S', rel='P'),
 'P14': dict(recs=['R14'], nohist='S'),
 'P15': dict(recs=['R15'], nohist='S'),
 'P16': dict(recs=['R16'], nohist='N', prior='P', rel='P', other='P'),
 'P17': dict(recs=['R17'], nohist='Y', sleep='P', undernut='P'),
 'P18': dict(recs=['R18'], nohist='Y', job='P'),
 'P19': dict(recs=['R19'], nohist='N', prior='Y', med='P'),
 'P20': dict(recs=['R20'], nohist='N', prior='Y', sleep='P', med='P'),
 'P21': dict(recs=['R21'], nohist='Partial', prior='Y', sleep='P', stim='P', med='P', bereave='B', job='P'),
 'P23': dict(recs=['R23'], nohist='Y', cannabis='P', job='P', isol='P'),
 'P24': dict(recs=['R24'], nohist='Y'),
 'P25': dict(recs=['R25'], nohist='N', prior='Y', med='P', rel='P'),
 'P27': dict(recs=['R27'], nohist='S', rel='B'),
 'P28': dict(recs=['R28'], nohist='S', rel='P'),
 'P29': dict(recs=['R29'], nohist='S'),
 'P30': dict(recs=['R30'], nohist='S'),
 'P31': dict(recs=['R31'], nohist='S'),
 'P32': dict(recs=['R32'], nohist='N', prior='Y', med='P'),
 'P33': dict(recs=['R33'], nohist='N', prior='Y', sleep='P', othsub='B', undernut='P'),
 'P34': dict(recs=['R34'], nohist='S', prior='P', stim='P', othsub='B'),
 'P36': dict(recs=['R36'], nohist='S', prior='P'),
 'P37': dict(recs=['R37'], nohist='Partial', sleep='P', stim='P', alcohol='P', othsub='P', bereave='B', job='P'),
 'P38': dict(recs=['R38'], nohist='Partial', sleep='P', cannabis='P', alcohol='P'),
 'P39': dict(recs=['R39'], nohist='Y', prior='P', sleep='P', alcohol='B', isol='P', undernut='P', other='P'),
 'P40': dict(recs=['R40'], nohist='N', prior='Y', sleep='P', alcohol='B', bereave='B', phys='B'),
 'P41': dict(recs=['R41'], nohist='N', prior='Y', sleep='P', cannabis='P', rel='P', job='P'),
 'P42': dict(recs=['R42'], nohist='Y', sleep='P'),
 'P43': dict(recs=['R43'], nohist='N', prior='Y', med='P'),
}
# nohist: Y explicit no-history line; I implicit (stable life, years without ill effect);
# Partial = no prior psychosis or mania stated with other history spelled out;
# S = silent; N = history stated.

TIER_A = ['prior','stim','cannabis','alcohol','othsub','med','bereave','rel','job','isol','phys','other']
TIER_B = ['sleep','undernut']
LABEL = {
 'prior':'Psychiatric history or earlier episode', 'stim':'Stimulant use', 'cannabis':'Cannabis use or a change in use',
 'alcohol':'Alcohol use or a history of heavy use', 'othsub':'Other drug or medication exposure',
 'med':'Psychiatric medication stopped, started or changed', 'bereave':'Bereavement',
 'rel':'Breakup, separation or relationship strain', 'job':'Job, study or financial pressure',
 'isol':'Living alone, isolation or relocation', 'phys':'Physical illness, injury or surgery',
 'other':'Other named stressor', 'sleep':'Sleep loss', 'undernut':'Undernutrition or weight loss'}

def has(p, keys, codes=('P','B','Y')):
    return any(PERSONS[p].get(k) in codes for k in keys)

if __name__ == '__main__':
    recs = [json.loads(l) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','records.jsonl'))]
    rtype = collections.Counter()
    for r in recs:
        t = r['record_type']
        t = 'court filing' if t.startswith('court') else 'case report' if 'case report' in t else 'first-person account' if t.startswith('first-person') else 'feature'
        rtype[t] += 1
    print('records', len(recs), dict(rtype), 'persons', len(PERSONS))
    assert sorted(sum((v['recs'] for v in PERSONS.values()), [])) == sorted(r['record_id'] for r in recs)
    print('\nFactor counts (persons):')
    for k in TIER_A + TIER_B:
        cur = sum(1 for p in PERSONS if PERSONS[p].get(k) in ('P','Y'))
        bg = sum(1 for p in PERSONS if PERSONS[p].get(k) == 'B')
        print(f'  {LABEL[k]:<50} current {cur:>2}  history {bg:>2}  any {cur+bg:>2}')
    anyA = [p for p in PERSONS if has(p, TIER_A)]
    anyB = [p for p in PERSONS if has(p, TIER_B)]
    anyAB = [p for p in PERSONS if has(p, TIER_A+TIER_B)]
    none = [p for p in PERSONS if p not in anyAB]
    print('\nany tier A', len(anyA), '| any tier B', len(anyB), '| any', len(anyAB), '| none', len(none), none)
    subs = ['stim','cannabis','alcohol','othsub']
    print('any substance (current or history):', sum(has(p, subs) for p in PERSONS), '| current only', sum(has(p, subs, ('P',)) for p in PERSONS))
    print('any loss/strain (bereave, rel):', sum(has(p, ['bereave','rel']) for p in PERSONS))
    nonprior = [p for p in PERSONS if not has(p, ['prior'])]
    print('no psychiatric history in record:', len(nonprior), '| of those with a non-history factor:', sum(has(p, [k for k in TIER_A if k!='prior']+TIER_B) for p in nonprior))
    # count factors per person
    nf = {p: sum(1 for k in TIER_A+TIER_B if PERSONS[p].get(k) in ('P','B','Y')) for p in PERSONS}
    print('factors per person distribution', sorted(collections.Counter(nf.values()).items()))
    print('persons with 2+ factors', sum(v>=2 for v in nf.values()))
    print('\nNo-history framing:')
    for code in ['Y','I','Partial','S','N']:
        grp = [p for p in PERSONS if PERSONS[p]['nohist']==code]
        a = [p for p in grp if has(p, TIER_A)]; b = [p for p in grp if not has(p, TIER_A) and has(p, TIER_B)]
        print(f'  {code:<8} n={len(grp):>2}  tierA {len(a)}  tierB-only {len(b)}  none {len(grp)-len(a)-len(b)}  {grp}')
    YI = [p for p in PERSONS if PERSONS[p]['nohist'] in ('Y','I')]
    print('explicit+implicit', len(YI), 'tierA', [p for p in YI if has(p,TIER_A)])
    # weighing by record type
    print('\nRecord weighs a non-AI factor, by type:')
    tab = collections.defaultdict(collections.Counter)
    for r in recs:
        t = r['record_type']; t = 'court filing' if t.startswith('court') else 'case report' if 'case report' in t else 'first-person account' if t.startswith('first-person') else 'feature'
        w = (r.get('record_weighs_nonAI_factor') or '')[:1]
        tab[t][{'Y':'Y','P':'Partial','N':'N'}.get(w, w)] += 1
    for t, c in tab.items(): print(' ', t, dict(c))
    for r in recs:
        if (r.get('record_weighs_nonAI_factor') or '').startswith(('Y','P')) and PERSONS[r['person_key']]['nohist'] in ('Y','I'):
            print('   weigh-in-nohist', r['record_id'], r['record_weighs_nonAI_factor'][:110])
    prod = collections.Counter()
    for p, v in PERSONS.items():
        r = next(x for x in recs if x['record_id']==v['recs'][0]); prod[r['product'].split(' (')[0].split(';')[0]] += 1
    print('\nproduct by person', dict(prod))
    gen = [r['record_id'] for r in recs if (r.get('general_section_vulnerability') or '').startswith('Y') and r['record_type'].startswith('court')]
    print('court filings with general vulnerability section:', gen)
