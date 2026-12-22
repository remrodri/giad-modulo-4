import zipfile,pandas as pd,numpy as np
from pathlib import Path
DATOS=Path(__file__).resolve().parents[1]/'Datos'
def read(s):return pd.read_csv(DATOS/(s+'_silver.csv'))
i=read('andinalog_inventory_tracking');p=read('andinalog_productos');t=read('andinalog_iot_telemetry');o=read('andinalog_wms_orders')
for c in ['fecha_ingreso','fecha_salida','fecha_vencimiento']:i[c]=pd.to_datetime(i[c])
i=i.merge(p[['producto_id','categoria_logistica']],on='producto_id',validate='many_to_one');i['vencido']=i.fecha_salida>i.fecha_vencimiento;i['vida']=(i.fecha_vencimiento-i.fecha_ingreso).dt.days;i['dias']=(i.fecha_salida-i.fecha_ingreso).dt.days
r=i[i.categoria_logistica=='Refrigerado'];print('INV',len(i),i.lote_id.nunique(),'REFR',len(r),'VENC',i.vencido.sum(),'VENCREFR',r.vencido.sum(),'VIDA',r.vida.value_counts().to_dict());print('COSTO', (i.loc[i.vencido,'cantidad_salida']*i.loc[i.vencido,'costo_unitario_bob']).sum());print('GLOBAL',i.cantidad_merma.sum()/i.cantidad_ingreso.sum())
for d in [30,40,45,50,60]:
 mask=(i.categoria_logistica=='Refrigerado')&i.vencido&(i.dias>d)&(i.fecha_ingreso+pd.to_timedelta(d,unit='D')<=i.fecha_vencimiento)
 print('SCENARIO',d,'evitables',mask.sum(),'anticipar',((i.categoria_logistica=='Refrigerado')&(i.dias>d)).sum())
prev=t[['viaje_id','minutos_desde_despacho','temperatura_cabina_c']].copy();print('DUP',prev.duplicated(['viaje_id','minutos_desde_despacho']).sum());prev.minutos_desde_despacho+=30;prev=prev.rename(columns={'temperatura_cabina_c':'anterior'});t=t.merge(prev,on=['viaje_id','minutos_desde_despacho'],how='left',validate='one_to_one');v=t.temperatura_cabina_c-t.anterior;y=t.desviacion_proximos_60min_flag.eq(1)
for name,m in [('variacion',v>.5),('actual',t.desviacion_termica_flag.eq(1)),('combinada',(v>.5)|t.desviacion_termica_flag.eq(1))]:
 print('REGLA',name,'alertas',m.sum(),'aciertos',(m&y).sum(),'precision',y[m].mean(),'cobertura',(m&y).sum()/y.sum(),'falsas',(m&~y).sum())
# FEFO: lote vencido, otro disponible en la misma ubicacion/producto despachado antes y con vencimiento posterior.
for onlyrefr in [True,False]:
 total=0;pairs=0
 for _,a in i[i.vencido].iterrows():
  b=i[(i.producto_id==a.producto_id)&(i.centro_distribucion==a.centro_distribucion)&(i.lote_id!=a.lote_id)]
  b=b[(b.fecha_salida<a.fecha_salida)&(b.fecha_vencimiento>a.fecha_vencimiento)&(b.fecha_salida>=a.fecha_ingreso)]
  if onlyrefr:b=b[b.fecha_salida<=a.fecha_vencimiento]
  total+=len(b)>0;pairs+=len(b)
 print('FEFO',onlyrefr,'lotes',total,'pares',pairs)
# Enlace por orden a lote: agrupar primero para no multiplicar cantidades.
dev=t.groupby('order_id').desviacion_termica_flag.max();ol=o[['order_id','lote_id']].merge(dev.rename('desv'),on='order_id',how='inner');lot=ol.groupby('lote_id').desv.max();j=i.merge(lot,on='lote_id',how='inner',validate='one_to_one')
for k,g in j.groupby('desv'):print('MERMA',k,len(g),g.cantidad_merma.sum()/g.cantidad_ingreso.sum(),(g.cantidad_merma/g.cantidad_ingreso).mean())
