# Base converter: 0x.. 0b.. 0o.. dec, or t:text
def asc(n):
  b=[]
  while n>0:
    b.insert(0,n&255)
    n>>=8
  s=""
  for c in b:
    s+=chr(c) if 32<=c<127 else "."
  return s
def num(n):
  print("Dec "+str(n))
  print("Hex "+hex(n)[2:].upper())
  print("Bin "+bin(n)[2:])
  if n>0:
    print("Asc "+asc(n))
def text(t):
  h=""
  for c in t:
    h+="%02X "%(ord(c)&255)
  print("Hex "+h)
  n=0
  for c in t:
    n=n*256+(ord(c)&255)
  print("Dec "+str(n))
def run():
  print("0xFF 0b101 0o17")
  print("123  or t:text")
  while True:
    s=input("> ").strip()
    if s=="":
      return
    try:
      l=s.lower()
      if l[:2]=="t:":
        text(s[2:])
      elif l[:2]=="0x":
        num(int(l[2:].replace(" ",""),16))
      elif l[:2]=="0b":
        num(int(l[2:],2))
      elif l[:2]=="0o":
        num(int(l[2:],8))
      else:
        num(int(l))
    except Exception as e:
      print("Err:",e)
