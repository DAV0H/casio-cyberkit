# CVSS v3.1 base score calculator
def ru(x):
  i=int(round(x*100000))
  if i%10000==0:
    return i/100000.0
  return (i//10000+1)/10.0
def ask(p,opts):
  while True:
    v=input(p+" "+"/".join(opts)+": ").strip().upper()
    if v in opts:
      return v
def score():
  av=ask("AV",["N","A","L","P"])
  ac=ask("AC",["L","H"])
  pr=ask("PR",["N","L","H"])
  ui=ask("UI",["N","R"])
  s=ask("S",["U","C"])
  c=ask("C",["H","L","N"])
  i=ask("I",["H","L","N"])
  a=ask("A",["H","L","N"])
  ch=s=="C"
  W={"H":0.56,"L":0.22,"N":0.0}
  AV={"N":0.85,"A":0.62,"L":0.55,"P":0.2}[av]
  AC={"L":0.77,"H":0.44}[ac]
  PR={"N":0.85,"L":0.68 if ch else 0.62,"H":0.5 if ch else 0.27}[pr]
  UI={"N":0.85,"R":0.62}[ui]
  iss=1-(1-W[c])*(1-W[i])*(1-W[a])
  if ch:
    imp=7.52*(iss-0.029)-3.25*(iss-0.02)**15
  else:
    imp=6.42*iss
  ex=8.22*AV*AC*PR*UI
  if imp<=0:
    b=0.0
  elif ch:
    b=ru(min(1.08*(imp+ex),10))
  else:
    b=ru(min(imp+ex,10))
  if b==0:
    sv="None"
  elif b<4:
    sv="Low"
  elif b<7:
    sv="Medium"
  elif b<9:
    sv="High"
  else:
    sv="Critical"
  print("AV:%s/AC:%s/PR:%s/UI:%s"%(av,ac,pr,ui))
  print("S:%s/C:%s/I:%s/A:%s"%(s,c,i,a))
  print("Score %.1f %s"%(b,sv))
  return b
def run():
  while True:
    score()
    if input("Again? y/EXE: ").strip().lower()!="y":
      return
