# VLSM / equal subnet splitter
M=0xFFFFFFFF
def ip2i(s):
  p=s.split(".")
  if len(p)!=4:
    raise ValueError("bad IP")
  n=0
  for x in p:
    v=int(x)
    if v<0 or v>255:
      raise ValueError("bad octet")
    n=n*256+v
  return n
def i2ip(n):
  return "%d.%d.%d.%d"%((n>>24)&255,(n>>16)&255,(n>>8)&255,n&255)
def parse(s):
  a,b=s.split("/")
  p=int(b)
  if p<0 or p>32:
    raise ValueError("bad prefix")
  mask=(M<<(32-p))&M
  return ip2i(a)&mask,p
def vlsm(net,p,hosts):
  end=net+(1<<(32-p))
  hs=sorted(hosts,reverse=True)
  cur=net
  out=[]
  for h in hs:
    b=2
    while (1<<b)-2<h:
      b+=1
    sz=1<<b
    if cur%sz:
      cur=(cur//sz+1)*sz
    if cur+sz>end:
      out.append((h,None,0))
      continue
    out.append((h,cur,32-b))
    cur+=sz
  return out
def show(net,q):
  sz=1<<(32-q)
  print(i2ip(net)+"/"+str(q))
  print(" 1st  "+i2ip(net+1))
  print(" last "+i2ip(net+sz-2))
def run():
  print("Network eg")
  print("192.168.1.0/24")
  while True:
    s=input("Net: ").strip()
    if s=="":
      return
    try:
      net,p=parse(s)
      print("1VLSM 2Equal split")
      c=input("# ").strip()
      if c=="1":
        hs=input("Hosts eg 50,20,2\n> ")
        hosts=[int(x) for x in hs.replace(" ",",").split(",") if x]
        n=0
        for h,a,q in vlsm(net,p,hosts):
          if a is None:
            print("%d hosts: NO ROOM"%h)
          else:
            print("%d hosts (%d)"%(h,(1<<(32-q))-2))
            show(a,q)
          n+=1
          if n%2==0:
            input("[EXE]")
      elif c=="2":
        q=int(input("New prefix /").strip().lstrip("/"))
        if q<p or q>30:
          raise ValueError("prefix %d-30"%p)
        cnt=1<<(q-p)
        sz=1<<(32-q)
        print("%d subnets, %d hosts"%(cnt,sz-2))
        for i in range(cnt):
          show(net+i*sz,q)
          if i%2==1 and i<cnt-1:
            if input("EXE/q: ").strip().lower()=="q":
              break
    except Exception as e:
      print("Err:",e)
