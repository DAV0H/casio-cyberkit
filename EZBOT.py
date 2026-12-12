# EZBOT v3 - offline chatbot
# + Casio CyberKit link
# fx-9750GIII
from random import randint

def pick(l):
  return l[randint(0,len(l)-1)]

SW={"i":"you","me":"you","my":"your",
"am":"are","im":"you're","you":"I",
"your":"my","myself":"yourself"}

def swap(t):
  o=[]
  for w in t.split():
    o.append(SW.get(w,w))
  return " ".join(o)

# ---- CyberKit link ----
# name you type -> module file
K=(("subnet","subnet"),("base","baseconv"),
("cipher","cipher"),("hash","hashes"),
("filesig","filesig"),("time","timecvt"),
("cvss","cvss"),("entropy","entropy"),
("ports","ports"),("vlsm","vlsm"),
("base64","b64"),("xor","xorbrute"),
("eventid","eventid"),("flash","flash"),
("actors","actors"),("url","urlchk"),
("quiz","logquiz"),("dance","dance"))

def load(n):
  try:
    return __import__(n)
  except:
    print("Can't load "+n+".py")
    return None

def unload(n):
  try:
    import sys
    for k in (n,"b64"):
      if k in sys.modules:
        del sys.modules[k]
  except:
    pass
  try:
    import gc
    gc.collect()
  except:
    pass

def kit(n,f,a):
  # load module n, call f(m,a)
  m=load(n)
  if m is None:
    return
  try:
    f(m,a)
  except Exception as e:
    print("Err:",e)
  del m
  unload(n)

def tools():
  s=""
  for k,f in K:
    if len(s)+len(k)>20:
      print(s)
      s=""
    s=s+k+" "
  print(s)
  print("open <tool>  or try:")
  print("port 22  event 4625")
  print("subnet 10.0.0.0/22")
  print("md5 abc  conv 0xFF")
  print("sig 89504E47")
  print("apt28  lazarus")
  print("url paypa1.top  quiz")
  print("dance")

def openk(a):
  for k,f in K:
    if a==k or a==f:
      print("-- "+k+" (EXE=back)")
      kit(f,lambda m,x:m.run(),None)
      print("-- back to EZBOT")
      return
  print("No tool "+a+". Type tools")

def h_md5(m,a):
  print(m.md5(m.tob(a)))
def h_sha(m,a):
  print(m.sha1(m.tob(a)))
def h_crc(m,a):
  print("%08x"%m.crc32(m.tob(a)))
def b_conv(m,a):
  l=a.lower()
  if l[:2]=="0x":
    m.num(int(l[2:],16))
  elif l[:2]=="0b":
    m.num(int(l[2:],2))
  elif l[:2]=="0o":
    m.num(int(l[2:],8))
  else:
    m.num(int(l))
def f_sig(m,a):
  r=m.look(a)
  if r:
    print(r[1])
  else:
    print("Unknown")

# word -> (module, function)
C={"port":("ports",lambda m,a:m.find(a)),
"event":("eventid",lambda m,a:m.find(a)),
"subnet":("subnet",lambda m,a:m.calc(a)),
"md5":("hashes",h_md5),
"sha1":("hashes",h_sha),
"crc":("hashes",h_crc),
"conv":("baseconv",b_conv),
"sig":("filesig",f_sig),
"actor":("actors",lambda m,a:m.find(a)),
"url":("urlchk",lambda m,a:m.check(a))}

# phrases that mean a threat actor
TA=(" apt2"," lazarus"," scattered spider",
" volt typhoon"," salt typhoon"," cozy bear",
" fancy bear"," nobelium"," sofacy",
" midnight blizzard"," forest blizzard",
" hidden cobra"," octo tempest")

def actorq(t):
  p=" "+t+" "
  for k in TA:
    if k in p:
      kit("actors",lambda m,a:m.find(a),t)
      return True
  return False

def kitcmd(raw):
  # finds "port 22" etc anywhere
  w=raw.split()
  for i in range(len(w)):
    k=w[i].lower()
    if k in C and i+1<len(w):
      a=" ".join(w[i+1:])
      if k not in ("md5","sha1","crc"):
        a=a.rstrip("?!")
      n,f=C[k]
      kit(n,f,a)
      return True
  return False

# ---- chat ----
R=[
(" i am ",["Why are you #?",
 "How long have you been #?"]),
(" im ",["Why are you #?",
 "Do you like being #?"]),
(" i feel ",["Why do you feel #?",
 "Does feeling # happen often?"]),
(" i want ",["Why do you want #?",
 "What if you got #?"]),
(" i need ",["Why do you need #?",
 "Would # really help?"]),
(" because ",["Is that the real reason?",
 "What else could explain it?"]),
(" hack",["Only hack what you own!",
 "Type tools for CyberKit."]),
(" cyber",["Type tools to see CyberKit.",
 "Blue team or red team?"]),
(" school",["How are classes going?",
 "What are you studying now?"]),
(" work",["Long shift today?",
 "How is work going?"]),
(" tired",["Get some sleep!",
 "Rest is part of the plan."]),
(" sad",["Sorry to hear that.",
 "What is bothering you?"]),
(" joke",["Why did the PC sneeze? It had a virus.",
 "I would tell a UDP joke, but you might not get it."]),
(" you ",["We are talking about you.",
 "Why do you ask about me?"]),
(" hello ",["Hi! What's up?","Hello!"]),
(" hi ",["Hey! How are you?","Hi!"]),
(" hey ",["Hey there!","What's up?"]),
(" yes ",["You seem sure.","OK, go on."]),
(" no ",["Why not?","Are you sure?"]),
]
D=["Tell me more.","Go on.",
"Interesting. Why?","I see.",
"How does that make you feel?"]

name=""

def reply(raw):
  global name
  t=raw.lower()
  for c in "?!.,'":
    t=t.replace(c,"")
  t=t.strip()
  if t in ("tools","help","kit"):
    tools()
    return None
  if t.startswith("open "):
    openk(t[5:].strip())
    return None
  if t in ("dance","dance for me","do a dance"):
    openk("dance")
    return None
  if t in ("quiz","log quiz"):
    openk("quiz")
    return None
  if kitcmd(raw):
    return None
  if actorq(t):
    return None
  if t.startswith("my name is "):
    name=t[11:].strip()
    if name:
      name=name[0].upper()+name[1:]
    return "Nice to meet you, "+name+"!"
  if "my name" in t and name:
    return "Your name is "+name+"."
  if t.startswith("calc "):
    e=raw.strip()[5:]
    for c in e:
      if c not in "0123456789+-*/(). ":
        return "Numbers only, please."
    try:
      return e+" = "+str(eval(e))
    except:
      return "Can't solve that."
  p=" "+t+" "
  for k,res in R:
    i=p.find(k)
    if i>=0:
      r=pick(res)
      rest=swap(p[i+len(k):].strip())
      return r.replace("#",rest)
  return pick(D)

print("EZBOT v3 + CyberKit")
print("tools=kit  bye=quit")
while True:
  raw=input("> ").strip()
  if raw.lower() in ("bye","quit","exit"):
    print("Bye!")
    break
  r=reply(raw)
  if r:
    print(r)
