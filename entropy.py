# Password entropy + offline crack time estimate
import math
def human(lg):
  # lg = log10(seconds)
  if lg<0:
    return "<1 sec"
  for n,u in ((31557600,"years"),(86400,"days"),(3600,"hours"),(60,"min"),(1,"sec")):
    l=lg-math.log10(n)
    if l>=0:
      if l>6:
        return "10^%d %s"%(int(l),u)
      return "%d %s"%(int(10**l),u)
  return "<1 sec"
def report(L,N):
  bits=L*math.log(N)/math.log(2)
  print("Pool %d  Len %d"%(N,L))
  print("Bits %.1f"%bits)
  lt=(bits-1)*math.log10(2)
  print("1e10/s GPU:")
  print(" "+human(lt-10))
  print("1e3/s online:")
  print(" "+human(lt-3))
def pool(p):
  n=0
  lo=up=di=sy=False
  for c in p:
    if c.islower():
      lo=True
    elif c.isupper():
      up=True
    elif c.isdigit():
      di=True
    else:
      sy=True
  return lo*26+up*26+di*10+sy*33
def run():
  while True:
    print("1Analyze password")
    print("2Length + pool")
    c=input("# ").strip()
    if c=="":
      return
    try:
      if c=="1":
        p=input("Pwd: ")
        if p:
          report(len(p),pool(p))
      elif c=="2":
        print("10dig 26low 52mix")
        print("62alnum 95print")
        N=int(input("Pool: "))
        L=int(input("Len: "))
        report(L,N)
    except Exception as e:
      print("Err:",e)
