# Threat actor pocket guide
# Data from DAV0H/threat-actor-tracker
# (MITRE ATT&CK, reviewed 2026-12-07)
# name, aliases, origin, motive,
# targets, notable ops
A=(
("APT29","Cozy Bear, Midnight Blizzard, NOBELIUM, The Dukes, UNC2452",
"Russia SVR (foreign intel)","Espionage",
"Govt (Europe/NATO), research, think tanks",
("2013-19 Operation Ghost","2015 DNC compromise","2019-21 SolarWinds supply chain")),
("APT28","Fancy Bear, Forest Blizzard, STRONTIUM, Sofacy, Sednit",
"Russia GRU unit 26165","Espionage, influence ops",
"Political campaigns, govt, military, anti-doping, NATO",
("2016 Clinton campaign/DNC","2014-18 WADA, OPCW ops","2022-24 Nearest Neighbor")),
("Scattered Spider","Octo Tempest, UNC3944, 0ktapus, Storm-0875",
"English-speaking criminals","Money: theft, extortion, ransomware",
"Telecom, tech, BPO, gaming, retail, airlines",
("2022 0ktapus SMS phishing","2023 MGM, Caesars","2025 UK retail (M&S)")),
("Volt Typhoon","Vanguard Panda, BRONZE SILHOUETTE, DEV-0391, Voltzite",
"China (state-sponsored)","Pre-position to disrupt infrastructure",
"US critical infrastructure incl. Guam",
("2022-24 KV router botnet","2024 Versa Director 0-day")),
("Salt Typhoon","OPERATOR PANDA, RedMike, GhostEmperor, UNC5807",
"China (state-backed)","Espionage",
"Telecoms, ISPs, govt, military, edge devices",
("2024 9+ US telecoms breached","2025 global advisory")),
("Lazarus Group","HIDDEN COBRA, Diamond Sleet, ZINC, Labyrinth Chollima",
"North Korea RGB","Espionage, sabotage, crypto theft",
"Crypto, banks, defense, media",
("2014 Sony Pictures wiper","2019-20 Dream Job lures","2025 Bybit $1.5B theft")),
)
def norm(s):
  o=""
  for c in s.lower():
    if c not in " -_.":
      o+=c
  return o
def keys(g):
  k=[norm(g[0])]
  for a in g[1].split(","):
    k.append(norm(a))
  return k
def show(g):
  n=0
  for t in ("== "+g[0],"AKA: "+g[1],"From: "+g[2],"Goal: "+g[3],"Hits: "+g[4]):
    print(t)
  print("Known ops:")
  for o in g[5]:
    print("- "+o)
def hit(s,ws):
  for g in A:
    for k in keys(g):
      if k in s or (len(s)>=3 and s in k):
        return g
      for w in ws:
        if len(w)>=4 and k.startswith(w):
          return g
  return None
def find(s):
  ws=[norm(w) for w in s.split()]
  g=hit(norm(s),ws)
  if g:
    show(g)
    return True
  print("Not in guide. Try:")
  lst()
  return False
def lst():
  for g in A:
    print(g[0])
def run():
  print("Group or alias")
  print("eg apt28  l=list")
  while True:
    s=input("> ").strip()
    if s=="":
      return
    if s.lower()=="l":
      lst()
    else:
      find(s)
