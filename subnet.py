# Subnet / CIDR calculator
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
def calc(s):
  if "/" in s:
    a,b=s.split("/")
    p=int(b)
  else:
    a=s
    p=24
  if p<0 or p>32:
    raise ValueError("bad prefix")
  ip=ip2i(a)
  mask=(M<<(32-p))&M
  net=ip&mask
  bc=net|(~mask&M)
  if p==32:
    f,l,h=net,net,1
  elif p==31:
    f,l,h=net,bc,2
  else:
    f,l,h=net+1,bc-1,2**(32-p)-2
  print("Net  "+i2ip(net)+"/"+str(p))
  print("Mask "+i2ip(mask))
  print("Bc   "+i2ip(bc))
  print("1st  "+i2ip(f))
  print("Last "+i2ip(l))
  print("Hosts "+str(h))
def run():
  print("IP/CIDR eg")
  print("10.0.5.9/22")
  while True:
    s=input("> ").strip()
    if s=="":
      return
    try:
      calc(s)
    except Exception as e:
      print("Err:",e)
