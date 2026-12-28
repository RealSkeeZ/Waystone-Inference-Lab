"""Does the way a folder list is written change how well a tiny model reads it? Made-up names only. Lists were fixed before the first run."""
import json, urllib.request, concurrent.futures as cf
W,A="Web","Android"
LISTS={
"1 look-alike apps":[("Maple Home App",W),("Maple Home App Grocery",W),("Maple Home App Tidy Up",W),("Maple Home App Spring Snapshot",W),("Maple Home App Add-ons 0.11.0",W),("Maple Home App Daily Steps 0.10.7",W),("Maple Watch Phone",W),("Oliver Household",W),("Budget Planner",W),("Route Offer Helper",A),("Route Offer Helper Earlier Copy",A),("Lantern Bridge",A),("Lantern Bridge Phase 2",A),("Lantern Clover Mobile",W),("Lantern Clover Stage",W),("Lantern Clover Assembly",W),("Lantern Granite Phone",W)],
"2 all different":[("Recipe Box",W),("Garden Timer",A),("Night Sky Map",W),("Coin Sorter",A),("Bird Journal",W),("Parking Finder",A),("Guitar Tuner",A),("Book Club",W),("Trail Weather",W),("Laundry Alarm",A),("Pet Records",W),("Puzzle Maker",W),("Fishing Log",A),("Movie Night",W),("Language Cards",A),("Bike Repair",W),("Holiday Lists",W)],
"3 many versions":[("Harbor Notes 1.0",W),("Harbor Notes 1.1",W),("Harbor Notes 1.2 Beta",W),("Harbor Notes 2.0",W),("Harbor Notes 2.0 Backup",W),("Harbor Notes Mobile",A),("Harbor Notes Mobile Old",A),("Comet Player",W),("Comet Player Dark",W),("Comet Player Lite",A),("Comet Player Lite 2",A),("Pixel Farm",W),("Pixel Farm Demo",W),("Pixel Farm Winter",W),("Tide Clock",A),("Tide Clock Final",A),("Tide Clock Final 2",A)],
"4 office folders":[("Invoices January",W),("Invoices February",W),("Invoices March",W),("Client Photos",W),("Client Photos Edited",W),("Tax Receipts",W),("Tax Receipts Scanned",W),("Payroll Draft",W),("Payroll Approved",W),("Meeting Notes",W),("Meeting Notes Archive",W),("Shipping Labels",W),("Store Hours",W),("Training Videos",W),("Training Videos Short",W),("Logo Files",W),("Logo Files New",W)],
"5 game projects":[("Dragon Kitchen",W),("Dragon Kitchen Deluxe",W),("Robot Soccer",A),("Robot Soccer League",A),("Moon Miner",W),("Moon Miner Prototype",W),("Castle Cats",A),("Castle Cats Online",A),("Turbo Snail",W),("Turbo Snail Kart",W),("Pirate Bakery",W),("Haunted Mailroom",W),("Haunted Mailroom Part 2",W),("Space Laundromat",A),("Cactus Golf",A),("Cactus Golf Night Mode",A),("Tiny Volcano",W)]}
LAYOUTS={"number first":"{n} {t} ({p})","label, number first":"Folder ID: {n} => {t} ({p})","number last":"{t} ({p}) {n}","number last and labeled":"{t} ({p}) => Folder ID: {n}"}
def ask(k,l,i,seed):
    d="\n".join(LAYOUTS[l].format(n=f"{j+1:02}",t=t,p=p) for j,(t,p) in enumerate(LISTS[k])); want=f"{i+1:02}"
    b=dict(messages=[dict(role="system",content="Look up the matching entry in the directory and output ONLY the 2-digit folder ID."),dict(role="user",content=f"Find the folder ID for {LISTS[k][i][0]}. Reply with just the 2-digit ID.\n\nDirectory:\n{d}")],temperature=0.05,top_k=50,repeat_penalty=1.05,seed=seed,max_tokens=200)
    r=urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:18977/v1/chat/completions",json.dumps(b).encode(),{"Content-Type":"application/json"}),timeout=60)
    a=json.load(r)["choices"][0]["message"]["content"].strip()
    return dict(list=k,layout=l,seed=seed,want=want,answer=a,ok=want in a and len(a)<=12)
if __name__=="__main__":
    with cf.ThreadPoolExecutor(4) as ex: rows=list(ex.map(lambda j:ask(*j),[(k,l,i,s) for k in LISTS for l in LAYOUTS for s in range(1,11) for i in range(17)]))
    json.dump(rows,open("results.json","w"),indent=0)
    for l in LAYOUTS:
        c={k:[sum(r["ok"] for r in rows if r["list"]==k and r["layout"]==l and r["seed"]==s) for s in range(1,11)] for k in LISTS}
        print(f"{l:26s}",{k[:1]:f"{min(v)}-{max(v)}" for k,v in c.items()},"total per run of 85:",[sum(c[k][s] for k in LISTS) for s in range(10)])
