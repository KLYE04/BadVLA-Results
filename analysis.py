from pathlib import Path
import csv
def rows(name):
    with Path(__file__).with_name(name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.reader(f))[1:]
data=rows('results_summary.csv')
rates=[]
for model,condition,size,n,k,rate,note in data:
    assert abs(int(k)/int(n)-float(rate))<1e-8
    rates.append(float(rate))
c0,t0,c,t,*scales=rates
tasks=rows('tasks.csv')
fail=sorted([int(r[2]) for r in tasks],reverse=True)
assert all(int(r[1])+int(r[2])==50 for r in tasks)
assert sum(fail)==30 and len(tasks)==10
print('ASR estimate: {:.1%}'.format(min(1,(1-t/t0)*c/c0)))
print('Difference in declines (pp):',round(100*((c-t)-(c0-t0)),2))
print('Top 3 failure share: {:.1%}'.format(sum(fail[:3])/sum(fail)))
print('Group success rates: {:.1%}, {:.1%}'.format(1-sum(fail[:3])/150,1-sum(fail[3:])/350))
print('Equal weights: {:.1%}; illustrative 2:1:1 weights: {:.1%}'.format(sum(scales)/3,(sum(scales)+scales[0])/4))
