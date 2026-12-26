# MINDEN választható tantárgy minden témaköréhez van-e érvényes óraterv (HU 1–8., ES 1–6.)?   python3 terv_lefed.py
import logging,os,sys
RUN=os.environ.get('RUN','/tmp/claude-0/run'); sys.path.insert(0,RUN); os.environ.update(DATABASE_URL='sqlite:///'+RUN+'/t3.db',SECRET_KEY='x',OPENAI_API_KEY='sk-x',PROBA_OLDAL='1'); logging.disable(logging.CRITICAL)
import curriculum_loader as C, oraterv, app as A
hi=ossz=lep=0
for ny,evek in (('hu',range(1,9)),('es',range(1,7))):
    for g in evek:
        L0=C.get_hu_subjects_for_grade(g) if ny=='hu' else C.get_loe_subjects_for_grade(g)
        for s in L0:
            k=s if isinstance(s,str) else (s.get('value') or s.get('file'))
            idegen='idegen_nyelv' in k.lower() or k=='extranjera'
            for nyv in ((['angol','nemet','spanyol'] if ny=='hu' else ['angol','francia','nemet']) if idegen else [None]):
                try: c=C.get_curriculum_for_chat(k,g,language=nyv)
                except Exception as e: print(ny,g,k,nyv,'HIBA',repr(e)[:140]); hi+=1; continue
                bad=[]
                for t in c.get('topic_catalog') or []:
                    ossz+=1; L=oraterv.lepesek(k,g,A._nyelv_kulcs(nyv),t); lep+=len(L)
                    if not L: bad.append(t['id'])
                if bad: hi+=len(bad); print(ny,g,k,nyv or '','NINCS TERV:',bad)
print('témakör összesen',ossz,'· lépés',lep,'· terv nélkül',hi)
