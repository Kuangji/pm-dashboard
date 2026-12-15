"""仅重算去身份汇总，不联网。运行 python3 evidence/check.py。"""
from pathlib import Path
import csv
from statistics import mean

base=Path(__file__).resolve().parent
def rows(file):
    with (base / file).open(encoding='utf-8') as f:
        result=list(csv.DictReader(f))
    assert all(None not in r and None not in r.values() for r in result)
    return result

p=rows('weekly-pairs.csv')
q=rows('quarters.csv')
o=rows('weekly-operations.csv')
assert len(p)==12 and len(o)==9 and len(q)==10
assert [r['week_26'] for r in p[3:]]==[r['week_26'] for r in o]
def total(rr,k):
    return sum(float(r[k]) for r in rr)
def delta(a,b):
    return f'{a:,.2f} → {b:,.2f}  Δ{b-a:+,.2f} ({b/a-1:+.2%})'
for start,end in [(7,9),(9,9),(10,10),(11,11),(10,11),(7,11)]:
    print('month',start,end)
    for metric in ('invoice_wan','book_wan','online_wan','csm_column_wan'):
        if metric=='csm_column_wan' and start<9: continue
        print(metric,delta(*(total([r for r in q if r['month'][:4]==year and start<=int(r['month'][5:])<=end],metric) for year in ('2025','2026'))))
for flag,rr in [('pre',p[:3]),('post',p[3:]),('clean', [r for r in p[3:] if r['week_26'] not in ('1016-1022','1113-1119','1204-1210')]),('first3',p[3:6]),('last3',p[-3:])]:
    print(flag,len(rr))
    for metric in ['leads_','overseas_','cn_phone_']+(['yt_uv','yt_pv','tt_uv','tt_pv','ig_uv','ig_pv'] if flag=='post' else []):
        print(metric,delta(*(total(rr,metric+y) for y in ('25','26'))))
    if flag=='post':
        print('share of observed reduction', (total(rr,'overseas_25')-total(rr,'overseas_26'))/(total(rr,'leads_25')-total(rr,'leads_26')))
        for ch in ['yt','tt','ig']:
            print(ch,delta(*(total(rr,ch+'_pv'+y)/total(rr,ch+'_uv'+y) for y in ['25','26'])))
for k in ['curation_tasks','curation_users','charged_parents','invited','net_communication','cs_new']:
    print('first4 -> last4 week average',k,delta(*(total(s,k)/4 for s in (o[:4],o[-4:]))))
for k in ['regular_active','regular_inactive']:
    for s in [o[:4],o[-4:],o[-3:]]:
        a,b=total(s,k+'_sent'),total(s,k+'_reply')
        print(k,s[0]['week_26'],int(a),int(b),f'{b/a:.3%}')
for k in ('agent_users','skills_users','plans_created','plans_active','agent_credit'):
    vals=[int(r[k]) for r in o[2:]]
    print(k,min(vals),max(vals),round(mean(vals),2))
out=rows('paired-outcomes.csv')
assert [r['week_26'] for r in out]==[r['week_26'] for r in o]
assert all(a['cs_new26']==b['cs_new'] and a['invite26']==b['invited'] and a['reg_active_reply26']==b['regular_active_reply'] and a['reg_active_sent26']==b['regular_active_sent'] for a,b in zip(out,o))
for key in ('cs_new','invite','favorite','new_task'):
    print(key, delta(total(out,key+'25'),total(out,key+'26')))
for y in ('25','26'):
    for cat in ('reg_active','reg_inactive'):
        sent,reply=[total(out,cat+x+y) for x in ('_sent','_reply')]
        print(cat,y,int(sent),int(reply),f'{reply/sent:.2%}')
ren=rows('renewals.csv')
for snap in ('20251215','20251229','20261214'):
    tmp=[r for r in ren if r['as_at']==snap and r['expiry'] in ('10','11')]
    print(snap,[(k,total(tmp,k)) for k in ('followable','cohort_renewed','lost','no_demand')])
    print('ratio',total(tmp,'cohort_renewed')/total(tmp,'followable'))
for j in range(9):
    sub=out[:j]+out[j+1:]
    print('remove',out[j]['week_26'],round((total(sub,'cs_new26')/total(sub,'cs_new25')-1)*100,1))
print('CS ratio if volume scaled, scenario only',total(out,'cs_new25')*total(p[3:],'cn_phone_26')/total(p[3:],'cn_phone_25'))
# 同期 SDR 表的日期标签和运营周不同。独立合计，不作商机联接。
channels=rows("channel-sdr.csv")
assert len(channels)==18
ys=[[r for r in channels if r['year']==y] for y in ('2025','2026')]
exceptions=set()
for y,rr in zip(['25','26'],ys):
    for i,(r,z) in enumerate(zip(rr,p[3:]),1):
        assert r['ops_period'].replace('/','') == z['week_'+y]
        assert all(int(r[a])==int(z[b+y]) for a,b in [('total','leads_'),('overseas','overseas_'),('web_phone_cn','cn_phone_')])
        def calc(*keys): return sum(int(r[k] or '0') for k in keys)
        discrep=(calc('total')-calc('reported_cn','overseas'),calc('web')-calc('overseas','web_phone_cn','web_no_phone_cn'),calc('total')-calc('web','wecom','email','events'))
        if any(discrep):
            print('reconciliation',y, i, r['ops_period'],discrep)
            exceptions.add(i)
assert exceptions=={2,3,4,6,9}
for variant,yr in [('all',ys),('strict',[[r for r in rr if int(r['pair']) not in exceptions] for rr in ys])]:
    for keys in [['total'],['web_phone_cn'],['web_no_phone_cn'],['wecom'],['email'],['beijing','shenzhen','hangzhou'],['beijing'],['shenzhen'],['hangzhou'],['sdr_nophone']]:
        print(variant,keys,delta(*(sum(total(rr,k) for k in keys) for rr in yr)))
# 检查 2026 年 11 月业绩差额、活动集中和同期调整
print('November proportion of book gap',round((384.59-261.26)/(628.49-491.81),4))
for exclude in [[],[5,7]]:
    print('SDR excluding pairs',exclude,delta(*(sum(total([r for r in rr if int(r['pair']) not in exclude],k) for k in ('beijing','shenzhen','hangzhou')) for rr in ys)))
for x in ('invite','favorite','cs_new'):
    print(x,'number of week pairs up',sum(int(r[x+'26'])>int(r[x+'25']) for r in out))

for key,adjust in [('invoice_wan',(20.42,39.95)),('book_wan',(27.54,37.02))]:
    print('two original Septembers',key,delta(*(total([r for r in q if r['month'].startswith(yr)],key)-correction for yr,correction in zip(['2025','2026'],adjust))))
a,b=64/139,45/114
half=1.96*(a*(1-a)/139+b*(1-b)/114)**0.5
print('rough independent CI (pp)',(a-b-half)*100,(a-b+half)*100)
# 较长时间窗。不串接旧“总收入”和新“开单”。
earlier=rows('lead-earlier.csv')
history=rows('historical.csv')
assert len(earlier)==11 and len(history)==15
from datetime import date
def weekstart(year,s):
    m,d=s.split('-')[0].split('/')
    return date(year,int(m),int(d))
assert all((weekstart(2026,r['week_26'])-weekstart(2025,r['week_25'])).days==364 for r in earlier)
for month in ('06','07','08','all'):
    ss=[r for r in earlier if r['window']==month or month=='all']
    for k in ('total','overseas','phone'):
        print('earlier',month,k,delta(*(total(ss,k+y) for y in ['25','26'])))
for start,end in [(1,3),(4,6),(1,6),(1,11)]:
    for m in ('invoice_wan','online_wan'):
        amounts=[]
        for y in ('2025','2026'):
            part=[r for r in history if r['period'][:4]==y and start<=int(r['period'][4:])<=end]
            other=[r for r in q if r['month'][:4]==y and start<=int(r['month'][5:])<=end]
            assert len(part)+len(other)==end-start+1
            amounts.append(total(part,m)+total(other,m))
        print('history',start,end,m,delta(*amounts))
        if start<=5<=end and m=='invoice_wan':
            print('including May addend',delta(amounts[0]+total(history,'extra_ambiguous'),amounts[1]))
for m in ['invoice_wan','online_wan']:
    h24=total(history[:2],m)
    print('Oct-Nov 2024-2026',m,delta(h24,total(q[-2:],m)))
for year in ('2025','2026'):
    rows_1011=[r for r in q if r['month'][:4]==year and r['month'][5:] in ('10','11')]
    for metric in ('invoice_wan','book_wan'):
        print('Oct->Nov',year,metric,delta(*(float(r[metric]) for r in rows_1011)))

# GA4 既有闭合漏斗，维度 channel，默认用户。只使用报告界面值。
from datetime import datetime
from itertools import permutations
from math import prod,isclose
ga=rows('ga-registration.csv')
for r in ga:
    days=(datetime.strptime(r['end'],'%Y%m%d')-datetime.strptime(r['start'],'%Y%m%d')).days+1
    assert days==(14 if r['window']=='14d' else 7)
    for c in ('','google_','email_'):
        assert 0 <= int(r[c+'submit'])<=int(r[c+'cta'])<=int(r[c+'signup'])
    for col in ['signup','cta','submit']:
        overlap=int(r['google_'+col])+int(r['email_'+col])-int(r[col])
        if overlap>0:
            # 3/06 样本报告末列分项和比总数多1，不用于结论。
            assert (r['start'],r['window'],col,overlap)==('20260306','check','submit',1)
            print('sampled GA rounding or overlap',r['start'],overlap)
g9=[r for r in ga if r['window']=='weekly']
assert len(g9)==18
for j in (0,1):
    assert [r['start'][4:] for r in g9[j::2]]==[r['week_'+str(j+25)][:4] for r in p[3:]]
g6=[z for a,b in zip(g9[::2],g9[1::2]) if a['coverage']==b['coverage']=='100' for z in (a,b)]
assert len(g6)==12
def factors(t):
    return (t[0],t[1]/t[0],t[2]/t[1])
def average_order_decomposition(a,b):
    # 每次只替换一个因素，把所有替换顺序的边际差额取平均。
    d=[0.0]*len(a)
    orders=list(permutations(range(len(a))))
    for order in orders:
        v=list(a)
        for i in order:
            prev=prod(v);v[i]=b[i]
            d[i]+=(prod(v)-prev)/len(orders)
    assert isclose(sum(d),prod(b)-prod(a),abs_tol=1e-7)
    return d
for name,rs in [('nine',g9),('six',g6),('14d',[r for r in ga if r['window']=='14d'])]:
    for c in ('','google_','email_'):
        x,y=[[int(total(b,c+k)) for k in ('signup','cta','submit')] for b in (rs[::2],rs[1::2])]
        print(name,c or 'all',x,y,'yoy',[round((b/a-1)*100,2) for a,b in zip(x,y)])
        print('rates',*[list(map(lambda z:round(100*z,2),[*factors(t)[1:],t[2]/t[0]])) for t in [x,y]])
        changes=average_order_decomposition(factors(x),factors(y))
        print('GA decomposition', [round(u,1) for u in changes],[round(u/(y[2]-x[2])*100,2) for u in changes])
for c in ('','google_','email_'):
    print(c or 'all','weeks with lower submit/signup',sum(int(a[c+'submit'])/int(a[c+'signup'])>int(b[c+'submit'])/int(b[c+'signup']) for a,b in zip(g9[::2],g9[1::2])))
print("Google proportion of GA submit reduction",round((7314-2491)/(8499-3183),4))

sa=rows('ga-saas.csv')
assert [(r['window'],r['start'],r['end'],r['coverage']) for r in sa]==[(r['window'],r['start'],r['end'],r['coverage']) for r in ga[:20]]
for name,d in [('nine',sa[:18]),('six',[r for a,b in zip(sa[:18:2],sa[1:18:2]) if a['coverage']==b['coverage']=='100' for r in [a,b]]),('direct14',sa[-2:])]:
    x,y=[[int(total(bb,k)) for k in ('visit','register')] for bb in (d[::2],d[1::2])]
    xx,yy=[[c[0],c[1]/c[0]] for c in (x,y)]
    print('site',name,x,y,delta(x[0],y[0]),delta(x[1],y[1]),xx[1],yy[1],average_order_decomposition(xx,yy))
# 两率对照的样本量只是量级估计，不是贡献指标的功效。
from math import ceil,sqrt
a,b=0.2,0.2*(19899-4000)/(19899*0.8-4000)
mu=(a+b)/2
print('n approx per arm',ceil(((1.96*sqrt(2*mu*(1-mu))+.842*sqrt(a*(1-a)+b*(1-b)))/(b-a))**2))


src = rows('ga-first-source.csv')
s9 = [r for r in src if r['window'] == 'weekly']
assert [(r['start'], r['end']) for r in s9] == [(r['start'], r['end']) for r in g9]
s7 = [r for a,b in zip(s9[::2],s9[1::2]) if a['coverage']==b['coverage']=='100' for r in (a,b)]
assert len(s7)==14
for label,rs in [('first9',s9),('first7',s7),('first14',[r for r in src if r['window']=='14d'])]:
    for k in ('signup','google_organic','direct','chatgpt_main_row'):
        print(label, k, delta(total(rs[::2],k),total(rs[1::2],k)))
for r in src:
    assert int(r['google_organic'])+int(r['direct'])+int(r['chatgpt_main_row'])<=int(r['signup'])
    assert r['chatgpt_main_medium'] in ('referral','ai-assistant')

host = rows('ga-host.csv')
for h in ('cn','www'):
    hs=[r for r in host if r['hostname']==h and r['window']!='check']
    assert [(r['window'],r['start'],r['end'],r['coverage']) for r in hs]==[(r['window'],r['start'],r['end'],r['coverage']) for r in ga[:20]]
    for r in hs:
        for pref in ('','google_','email_'):
            assert int(r[pref+'signup'])>=int(r[pref+'cta'])>=int(r[pref+'submit'])
    for label,rs in [('nine',hs[:18]),('both100',[v for v in hs[:18] if v['start'] in {r['start'] for r in g6}]),('direct14',hs[-2:])]:
        for pref in ('','google_','email_'):
            x,y=[[int(total(bb,pref+k)) for k in ('signup','cta','submit')] for bb in (rs[::2],rs[1::2])]
            xx,yy=[[c[0],c[2]/c[0]] for c in (x,y)]
            print(h,label,pref or 'all',x,y,
                  'yoy',*[f'{b/a-1:+.2%}' for a,b in zip(x,y)],
                  'rates',*[f'{v:.2%}' for v in [xx[1],yy[1]]],
                  'breakdown',*[round(v,2) for v in average_order_decomposition(xx,yy)])
        print(h,label,'pairs with lower submit/signup',
              sum(int(a['submit'])/int(a['signup'])>int(b['submit'])/int(b['signup']) for a,b in zip(rs[::2],rs[1::2])))

prev,current = [sum(float(r['book_wan']) for r in q if r['month'] in (str(y)+'-10',str(y)+'-11')) for y in (2025,2026)]
d=1-current/prev
assert isclose(prev-current,136.68)
print('booking gap',d,'share of Nov',(384.59-261.26)/(prev-current))
for base_share in (.3,.5,.7,1):
    g=(1-d/base_share)
    print('mix',base_share,[f'{g/v-1:+.1%}' for v in (.9,.8,.7,.6)],f'{1-g:.1%}')
    assert isclose((1-base_share)*prev+base_share*prev*g,current)
