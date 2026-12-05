# Forensic timestamp converter (all UTC)
def civ(z):
  z+=719468
  era=z//146097
  doe=z-era*146097
  yoe=(doe-doe//1460+doe//36524-doe//146096)//365
  y=yoe+era*400
  doy=doe-(365*yoe+yoe//4-yoe//100)
  mp=(5*doy+2)//153
  d=doy-(153*mp+2)//5+1
  m=mp+3 if mp<10 else mp-9
  if m<=2:
    y+=1
  return y,m,d
def days(y,m,d):
  if m<=2:
    y-=1
  era=y//400
  yoe=y-era*400
  doy=(153*(m-3 if m>2 else m+9)+2)//5+d-1
  doe=yoe*365+yoe//4-yoe//100+doy
  return era*146097+doe-719468
def fmt(t):
  y,m,d=civ(t//86400)
  r=t%86400
  return "%04d-%02d-%02d"%(y,m,d),"%02d:%02d:%02d UTC"%(r//3600,r//60%60,r%60)
def show(t):
  a,b=fmt(t)
  print(a)
  print(b)
def val(s):
  s=s.strip().lower().replace(" ","")
  if s[:2]=="le":
    h=s[2:]
    n=0
    for i in range(len(h)-2,-1,-2):
      n=n*256+int(h[i:i+2],16)
    return n
  if s[:2]=="0x":
    return int(s[2:],16)
  return int(s)
def run():
  while True:
    print("1Unix   2->Unix")
    print("3FILETIME 4FAT")
    print("5WebKit 6HFS+")
    print("hex: 0x.. or le..")
    c=input("# ").strip()
    if c=="":
      return
    try:
      if c=="1":
        show(val(input("Secs: ")))
      elif c=="2":
        s=input("YYYY-MM-DD HH:MM:SS\n> ").strip()
        p=s.replace("-"," ").replace(":"," ").split()
        p=[int(x) for x in p]+[0,0,0]
        print(days(p[0],p[1],p[2])*86400+p[3]*3600+p[4]*60+p[5])
      elif c=="3":
        v=val(input("FILETIME: "))
        show(v//10000000-11644473600)
      elif c=="4":
        v=val(input("DateTime32: "))
        dt=v>>16
        tm=v&0xFFFF
        print("%04d-%02d-%02d"%(1980+(dt>>9),(dt>>5)&15,dt&31))
        print("%02d:%02d:%02d local"%(tm>>11,(tm>>5)&63,(tm&31)*2))
      elif c=="5":
        show(val(input("WebKit us: "))//1000000-11644473600)
      elif c=="6":
        show(val(input("HFS+ secs: "))-2082844800)
    except Exception as e:
      print("Err:",e)
