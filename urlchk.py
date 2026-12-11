# Phishing URL red-flag checker
# Rules from DAV0H/phishing-analyzer
B=("paypal","microsoft","office","apple","amazon",
"google","netflix","chase","wellsfargo",
"bankofamerica","ups","fedex","usps","dhl",
"docusign","dropbox","linkedin","facebook",
"instagram","coinbase","irs")
S=("bit.ly","tinyurl.com","t.co","goo.gl","ow.ly",
"is.gd","buff.ly","rebrand.ly","cutt.ly",
"shorturl.at","rb.gy")
T=("zip","mov","top","xyz","click","country",
"gq","tk","ml","cf","ga","work","support",
"rest","fit","cam")
H={"0":"o","1":"l","3":"e","4":"a","5":"s",
"7":"t","@":"a","$":"s","!":"i","|":"l"}
def lev(a,b):
  p=list(range(len(b)+1))
  for i in range(len(a)):
    c=[i+1]
    for j in range(len(b)):
      c.append(min(p[j+1]+1,c[j]+1,p[j]+(a[i]!=b[j])))
    p=c
  return p[-1]
def split2(s,seps):
  o=[]
  w=""
  for c in s:
    if c in seps:
      o.append(w)
      w=""
    else:
      w+=c
  o.append(w)
  return o
def isip(h):
  p=h.split(".")
  if len(p)!=4:
    return False
  for x in p:
    if not x.isdigit():
      return False
  return True
def look(host):
  # brand the host imitates, or None
  parts=host.split(".")
  base=".".join(parts[-2:])
  label=parts[-2] if len(parts)>1 else host
  sub=parts[:-2]
  clean=""
  for c in label:
    clean+=H.get(c,c)
  for b in B:
    if label==b:
      return None
  for b in B:
    if clean==b and label!=b:
      return b
    if clean!=b and ((len(b)>=5 and b in clean) or b in split2(clean,"-_")):
      return b
    if len(b)>=5 and 0<lev(clean,b)<=2:
      return b
    if b in sub:
      return b
  return None
def check(u):
  u=u.strip().lower()
  f=[]
  if u.startswith("http://"):
    f.append("No HTTPS")
  if "://" in u:
    u=u.split("://",1)[1]
  a=split2(u,"/?#")[0]
  if "@" in a:
    f.append("@ hides real host")
    a=a.split("@")[-1]
  if ":" in a:
    a=a.split(":")[0]
    f.append("Unusual port")
  if isip(a):
    f.append("Raw IP address")
  else:
    if a in S:
      f.append("URL shortener")
    if "xn--" in a:
      f.append("Punycode (homograph)")
    tld=a.split(".")[-1]
    if tld in T:
      f.append("Risky TLD ."+tld)
    if a.count(".")>=4:
      f.append("Too many subdomains")
    if a.count("-")>=3:
      f.append("Many hyphens")
    b=look(a)
    if b:
      f.append("Looks like "+b)
  if len(u)>75:
    f.append("Very long URL")
  print("Host: "+a)
  if f:
    for x in f:
      print("! "+x)
    print("Risk: "+("HIGH" if len(f)>=2 else "MEDIUM"))
  else:
    print("No red flags found")
    print("(not proof it's safe)")
def run():
  print("Type a URL")
  print("eg paypa1-login.top")
  while True:
    s=input("> ").strip()
    if s=="":
      return
    check(s)
