# Single-byte XOR brute force
# Input hex, or b:base64
def data(s):
  s=s.strip()
  if s[:2].lower()=="b:":
    import b64
    return b64.dec(s[2:])
  s=s.replace(" ","")
  if len(s)%2:
    raise ValueError("odd hex")
  return [int(s[i:i+2],16) for i in range(0,len(s),2)]
F="etaoinshrdlu"
def score(b):
  t=0
  for c in b:
    if c<32 or c>126:
      if c not in (9,10,13):
        return -1
      continue
    if c==32:
      t+=3
    elif 97<=c<=122:
      t+=3 if chr(c) in F else 2
    elif 65<=c<=90:
      t+=2 if chr(c+32) in F else 1
    elif not 48<=c<=57:
      t-=1
  return t
def brute(b,crib=""):
  r=[]
  cl=crib.lower()
  for k in range(256):
    x=[c^k for c in b]
    s=score(x)
    if crib:
      t="".join([chr(c) for c in x]).lower()
      if cl not in t:
        continue
      s=max(s,0)+1000
    if s>=0:
      r.append((s,k,x))
  r.sort(key=lambda z:-z[0])
  return r
def run():
  print("Hex, or b:base64")
  while True:
    s=input("> ")
    if s.strip()=="":
      return
    try:
      b=data(s)
      cr=input("Crib (EXE=none): ")
      r=brute(b,cr)
      if not r:
        print("No printable key")
      for i in range(min(5,len(r))):
        k=r[i][1]
        t="".join([chr(c) if 32<=c<127 else "." for c in r[i][2]])
        print("k=%02X '%s'"%(k,chr(k) if 32<=k<127 else "?"))
        print(t)
        if i<min(5,len(r))-1:
          if input("EXE/q: ").strip().lower()=="q":
            break
    except Exception as e:
      print("Err:",e)
