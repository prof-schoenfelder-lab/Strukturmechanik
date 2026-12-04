import csv,sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
f=sys.argv[1]
r=list(csv.reader(open(f),delimiter=";"))[1:]
t=[float(a.replace(",",".")) for a,_,_ in r][1:]; F=[float(c)/1000 for *_,c in r][1:]
p=[(x-1)*4 for x in t]
plt.rcParams.update({"font.size":15,"font.family":"Source Sans Pro"})
fig,ax=plt.subplots(figsize=(10,6))
ax.plot([0]+p,[29.6]+F,"o-",color="#009EE3",lw=2.5,label="FE, mit Vorspannung (Stufe 3)")
ax.plot([0,4],[29.6,29.6+0.17*18.4],"--",color="#022541",lw=2,label="Verspannungsschaubild, mittige Last (Kraftverhältnis 0,17)")
ax.plot([0,4],[0,35.234],":",color="#E5007D",lw=2,label="FE, ohne Vorspannung (Stufe 2)")
ax.axhline(29.6,color="#BEC3C6",lw=1)
ax.set_xlabel("Innendruck in MPa"); ax.set_ylabel("Schraubenkraft in kN")
ax.set_xlim(0,4); ax.set_ylim(0,45); ax.grid(color="#E2E8EC")
ax.legend(loc="lower right",frameon=False,fontsize=13)
ax.xaxis.set_major_formatter(lambda x,_: f"{x:g}".replace(".",","))
for s in ("top","right"): ax.spines[s].set_visible(False)
fig.text(0.01,0.01,"Flanschrohr Stufe 3, Rampe 20 Substeps, ANSYS 2025 R2 Pool, 03.12.2026, P5_S3_Rampe_4MPa.csv",fontsize=9,color="#888")
fig.tight_layout(rect=(0,0.03,1,1)); fig.savefig(sys.argv[2],dpi=130)
