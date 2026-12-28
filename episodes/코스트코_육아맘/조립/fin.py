import os,re,json
sp={'168':'hf/168_fix.png','234':'img_test/234_fix.png'}
def base(k):
    if k in sp:return sp[k]
    for p in (f'fix/{k}.png',f'hf/{k}.png',f'src/{k}.png'):
        if os.path.exists(p):return p
R=json.load(open('promptG/cuts.json'));ids=[str(c['id']) for c in (R if isinstance(R,list) else R.values())]
ids=[i.zfill(3) if i.isdigit() else i for i in ids]

LOGO=['006','018','026','044','189','190','192','193','194','214','267']
def best(k):
    return f'logo/{k}.png' if k in LOGO and os.path.exists(f'logo/{k}.png') else base(k)
