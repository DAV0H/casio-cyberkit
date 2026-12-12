# Cyber toolkit launcher
T=(("Subnet","subnet"),("Base","baseconv"),("Cipher","cipher"),("Hash","hashes"),("FileSig","filesig"),("Time","timecvt"),("CVSS","cvss"),("Entropy","entropy"),("Ports","ports"),("VLSM","vlsm"),("Base64","b64"),("XOR","xorbrute"),("EventID","eventid"),("Flash","flash"),("Actors","actors"),("URLchk","urlchk"),("LogQuiz","logquiz"),("Dance","dance"))
def show():
  i=0
  while i<len(T):
    a="%d %s"%(i+1,T[i][0])
    if i+1<len(T):
      a=a+" "*(11-len(a))+"%d %s"%(i+2,T[i+1][0])
    print(a)
    i+=2
def main():
  while True:
    print("== CYBER KIT ==")
    show()
    c=input("# (EXE=quit): ").strip()
    if c=="":
      return
    try:
      n=int(c)-1
      name=T[n][1]
    except:
      continue
    m=__import__(name)
    try:
      m.run()
    except Exception as e:
      print("Err:",e)
    del m
    try:
      import sys
      for k in (name,"b64"):
        if k in sys.modules:
          del sys.modules[k]
    except:
      pass
    try:
      import gc
      gc.collect()
    except:
      pass
main()
