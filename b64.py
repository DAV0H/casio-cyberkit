# Base64 encode/decode (text or hex)
A="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
def enc(b):
  o=""
  for i in range(0,len(b),3):
    n=len(b)-i
    v=b[i]<<16
    if n>1:
      v|=b[i+1]<<8
    if n>2:
      v|=b[i+2]
    o+=A[(v>>18)&63]+A[(v>>12)&63]
    o+=A[(v>>6)&63] if n>1 else "="
    o+=A[v&63] if n>2 else "="
  return o
def dec(s):
  s=s.strip().replace(" ","").replace("-","+").replace("_","/")
  s=s.rstrip("=")
  b=[]
  v=0
  n=0
  for ch in s:
    i=A.find(ch)
    if i<0:
      raise ValueError("bad char "+ch)
    v=(v<<6)|i
    n+=6
    if n>=8:
      n-=8
      b.append((v>>n)&255)
      v&=(1<<n)-1
  return b
def h2b(h):
  h=h.replace(" ","")
  if len(h)%2:
    raise ValueError("odd hex")
  return [int(h[i:i+2],16) for i in range(0,len(h),2)]
def txt(b):
  o=""
  for c in b:
    o+=chr(c) if 32<=c<127 else "."
  return o
def hx(b):
  return "".join(["%02X"%c for c in b])
def run():
  while True:
    print("1Text->B64 2B64->Text")
    print("3Hex->B64  4B64->Hex")
    c=input("# ").strip()
    if c=="":
      return
    try:
      if c=="1":
        print(enc([ord(x)&255 for x in input("Text: ")]))
      elif c=="2":
        print(txt(dec(input("B64: "))))
      elif c=="3":
        print(enc(h2b(input("Hex: "))))
      elif c=="4":
        print(hx(dec(input("B64: "))))
    except Exception as e:
      print("Err:",e)
