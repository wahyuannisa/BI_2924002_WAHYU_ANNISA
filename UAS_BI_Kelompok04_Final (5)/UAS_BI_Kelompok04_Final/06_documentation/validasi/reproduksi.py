from pathlib import Path
import pandas as pd, numpy as np
E=Path(__file__).resolve().parent
A=E.parent.parent/'02_data_clean'
raw=E.parent.parent/'01_data_raw'/'sample_-_superstore.xlsx'
d,p,r=[pd.read_excel(raw,s) for s in ('Orders','People','Returns')]
O='Order ID';T='Order Date';U='Customer ID';H='Sub-Category'
assert d['Row ID'].is_unique and r[O].is_unique and p.Region.is_unique and r[O].isin(d[O]).all() and d.Region.isin(p.Region).all()
assert not sum(x.isna().sum().sum() for x in [d,p,r]) and d.Discount.between(0,1).all() and (d['Ship Date']>=d[T]).all()
assert d.groupby(O)[[T,'Region','Segment']].nunique().max().max()==1
x=d.merge(r,on=O,how='left',validate='many_to_one')
x.Returned=x.Returned.fillna('No')
x['ProductKey']=x['Product ID']+'|'+x['Product Name']
x['Discount Band']=pd.cut(x.Discount,[-1,0,.1,.2,.3,1],labels=['0%','>0–10%','>10–20%','>20–30%','>30%']).astype(str)
assert len(x)==len(d)==10194 and x.groupby('ProductKey')[['Category',H]].nunique().max().max()==1
def k(g):
 s=g.Sales.sum();v=g.Profit.sum();n=g[O].nunique();t=g.loc[g.Returned=='Yes',O].nunique()
 return [len(g),n,s,v,v/s,g.Quantity.sum(),g.Discount.mean(),(g.Profit<0).mean(),s/n,t,t/n,g[U].nunique()]
def tab(groups):
 return pd.DataFrame([[i,*k(g)]for i,g in groups],columns=['Filter','Baris','Orders','Sales','Profit','Margin','Unit','Diskon','Rugi','AOV','Retur','Rate','Pelanggan'])
allk=tab([('Total',x),('East Jan 2024',x[(x.Region=='East')&(x[T].dt.strftime('%Y-%m')=='2024-01')]),*x.groupby('Region'),*x.groupby(x[T].dt.year),*x.groupby('Discount Band'),*x.groupby('Segment'),*x.groupby('Category'),*x.groupby(H)])
z=[]
for f in E.glob('M14_Export*.csv'):
 a=pd.read_csv(f,sep=';').iloc[0];b=k(x[x.Region==a.iloc[0]])
 for i,j,m in [(1,1,'Orders'),(2,2,'Sales'),(3,3,'Profit'),(4,10,'Return %')]:
  val=float(str(a.iloc[i]).strip('%'));v=b[j]*(100 if i==4 else 1);z.append([a.iloc[0],m,v,val,v-val,abs(v-val)<.00501])
for _,a in pd.read_csv(next(E.glob('M14_07*'))).iterrows():
 h=a['Sub-Category']
 if h not in set(x[H]):continue
 b=k(x[x[H]==h])
 for i,j,m in [(0,1,'Orders'),(2,2,'Sales'),(3,3,'Profit'),(5,9,'Retur')]:
  v=b[j];val=a.iloc[i];z.append([h,m,v,val,v-val,abs(v-val)<.00501])
check=pd.DataFrame(z,columns=['Filter','KPI','Sumber','Ekspor M14','Delta','Lulus'])
monthly=x.groupby(x[T].dt.to_period('M')).Sales.sum()
test=pd.DataFrame({'Aktual':monthly,'Naif 12':monthly.shift(12),'Naif 1':monthly.shift(1)}).tail(12)
for i in [1,12]:test['AE '+str(i)]=(test.Aktual-test['Naif '+str(i)]).abs()
test.index=test.index.astype(str)
if __name__=='__main__':
 print(allk.head(15).round(4).to_string(index=False));print(check.Lulus.value_counts(),test.mean(),test.sum())
 print(x[x[H]=='Tables'].groupby('Region')[['Sales','Profit']].sum())
 for c in ['Sales','Profit']:
  a,b=d[c].quantile([.25,.75]);print(c,a,b,(~d[c].between(a-1.5*(b-a),b+1.5*(b-a))).sum())
 assert check.Lulus.all() and len(check)==84
 assert np.allclose([x.Sales.sum(),x.Profit.sum(),x.Quantity.sum(),x[O].nunique()],[2326534.35,292296.81,38654,5111],rtol=0,atol=.005)
 print('Kontrol sumber dan ekspor M14 lulus. Pembanding berasal dari ekspor historis P14.')
if __name__=='__main__':
 clean=A/'Superstore_Clean.xlsx'
 model=pd.read_excel(clean,sheet_name=None)
 l=model['Fact_OrderLines']
 pd.testing.assert_frame_equal(x[l.columns].sort_values('Row ID').reset_index(drop=True),l.sort_values('Row ID').reset_index(drop=True),check_dtype=False)
 for name,cols,prefix in [('Fact_OrderSummary',[O],'Order '),('Fact_OrderCategory',[O,H],'Category ')]:
  m=model[name]
  assert not m.duplicated(cols).any()
  for field in ['Sales','Profit','Quantity']:
   left=x.groupby(cols)[field].sum().sort_index()
   right=m.set_index(cols)[prefix+field].sort_index()
   assert left.index.equals(right.index) and np.allclose(left,right,rtol=0,atol=1e-6)
 for name,col in [('Dim_Date','Date'),('Dim_Customer',U),('Dim_Product','ProductKey'),('Dim_Region','Region')]:
  dim=model[name][col]
  assert dim.is_unique and l[T if col=='Date' else col].isin(dim).all()
 assert model['Dim_Date'].Date.diff().dropna().dt.days.eq(1).all()
 print('Detail, agregat, kunci, dan kalender lulus.')

def ring(g):
 return pd.Series(dict(n=len(g),pesanan=g[O].nunique(),rugi=(g.Profit<0).sum(),penjualan=g.Sales.sum(),laba=g.Profit.sum(),margin=g.Profit.sum()/g.Sales.sum(),retur=g[g.Returned=='Yes'][O].nunique()))
h=x[x.Discount>.30];l=x[x.Discount<=.30]
print('Irisan pesanan',len(set(h[O])&set(l[O])), 'retur item',sum(x.Returned=='Yes'),'rugi',sum(x.Profit<0),'pelanggan',x[U].nunique())
print('West lainnya',ring(x[x.Region!='West']))
print('Tahun dan diskon tinggi')
for i,g in h.groupby(h[T].dt.year):print(i,ring(g).round(5).tolist())
print('Subkategori')
for i,g in h.groupby(H):print(i,ring(g).round(5).tolist())
print('Tanpa diskon tinggi',ring(l))
print('Tabel',x[x[H]=='Tables'].groupby('Region').Discount.mean())
print('Retur wilayah per tahun')
for i,g in x.groupby(x[T].dt.year):
 print(i,[(j,int(k(a)[9]),int(k(a)[1]),round(k(a)[10]*100,2)) for j,a in g.groupby(g.Region=='West')])
print(test.round(2).to_string());print('menang',sum(test['AE 12']<test['AE 1']))
print('periode',x[T].min(),x[T].max(),x[O].nunique(),x.groupby([O,H]).ngroups)
print('MAE tanpa triwulan pertama',test.iloc[3:].mean())
print('MAE paruh', test.iloc[:6].mean(),test.iloc[6:].mean())
print('tinggi pesanan',ring(h));print('Z',x[U].nunique(),x.groupby('Product ID')['Product Name'].nunique().gt(1).sum(),x.ProductKey.nunique())
print('agregat',x.groupby('Segment')[['Sales','Profit']].sum())
g=x.groupby(['ProductKey',x.Discount.gt(.3)]).agg(p=('Profit','sum'),s=('Sales','sum'),n=('Row ID','size'))
pairs=g.unstack().dropna()
marg=pairs.p/pairs.s
for minimo in (1,2,3,5):
 idx=(pairs.n.min(axis=1)>=minimo)
 rr=marg[idx]
 print('batas',minimo,len(rr),(rr[True]<rr[False]).sum(),(rr[True]==rr[False]).sum(),rr.median().values*100,(rr[True]-rr[False]).median()*100,pairs.n[idx].sum().to_list())
print(allk.iloc[6:15].to_string(index=False))

assert len(pairs)==546 and (marg[True]<marg[False]).all()
assert len(set(h[O])&set(l[O]))==544
assert (test['AE 12']<test['AE 1']).sum()==7
assert len(h)==1185 and (h.Profit<0).sum()==1159
assert len(x[x.Returned=="Yes"])==800 and x.groupby([O,H]).ngroups==9340
assert len(set(x[O]))==5111 and x.groupby(O)[U].nunique().gt(1).sum()==2
assert (x.groupby('Product ID')['Product Name'].nunique()>1).sum()==32
print("Uji angka artikel lulus.")
