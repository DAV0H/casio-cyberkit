# Classic ciphers
def pause():
  input("[EXE]")
def shift(s,k):
  o=""
  for c in s:
    if "a"<=c<="z":
      o+=chr((ord(c)-97+k)%26+97)
    elif "A"<=c<="Z":
      o+=chr((ord(c)-65+k)%26+65)
    else:
      o+=c
  return o
def vig(s,key,d):
  k=[ord(c)-65 for c in key.upper() if "A"<=c<="Z"]
  if not k:
    return s
  o=""
  i=0
  for c in s:
    if c.isalpha():
      v=k[i%len(k)]
      o+=shift(c,-v if d else v)
      i+=1
    else:
      o+=c
  return o
def atbash(s):
  o=""
  for c in s:
    if "a"<=c<="z":
      o+=chr(219-ord(c))
    elif "A"<=c<="Z":
      o+=chr(155-ord(c))
    else:
      o+=c
  return o
def xenc(s,k):
  o=""
  for i in range(len(s)):
    o+="%02X"%((ord(s[i])^ord(k[i%len(k)]))&255)
  return o
def xdec(h,k):
  h=h.replace(" ","")
  o=""
  for i in range(0,len(h)-1,2):
    v=int(h[i:i+2],16)^ord(k[(i//2)%len(k)])
    o+=chr(v) if 32<=v<127 else "."
  return o
def freq(s):
  d={}
  n=0
  for c in s.upper():
    if "A"<=c<="Z":
      d[c]=d.get(c,0)+1
      n+=1
  t=sorted(d.items(),key=lambda x:-x[1])
  for c,v in t[:6]:
    print("%s %d %d%%"%(c,v,v*100//n))
  if t:
    print("E? shift "+str((ord(t[0][0])-69)%26))
def run():
  while True:
    print("1Caesar 2Brute")
    print("3Vigen  4XOR")
    print("5Atbash 6Freq")
    c=input("# ").strip()
    if c=="":
      return
    try:
      if c=="1":
        s=input("Text: ")
        k=int(input("Shift: "))
        print(shift(s,k))
      elif c=="2":
        s=input("Text: ")
        for k in range(1,26):
          print("%2d %s"%(k,shift(s,-k)))
          if k%5==0:
            pause()
      elif c=="3":
        d=input("e/d: ").strip().lower()=="d"
        s=input("Text: ")
        k=input("Key: ")
        print(vig(s,k,d))
      elif c=="4":
        d=input("e/d: ").strip().lower()=="d"
        s=input("Hex: " if d else "Text: ")
        k=input("Key: ")
        print(xdec(s,k) if d else xenc(s,k))
      elif c=="5":
        print(atbash(input("Text: ")))
      elif c=="6":
        freq(input("Text: "))
    except Exception as e:
      print("Err:",e)
