#!/usr/bin/env python3
"""Generate the Branton Vale Council synthetic telemetry lake.
Fixed seed 20261220. Stdlib only. LF line endings.
DNS sampling: the full DNS list is built first, then only records
whose index is a multiple of 3 are kept (1-in-3 sampling), exactly as
PROVENANCE.md states."""
import csv, pathlib, random
ROOT = pathlib.Path(__file__).resolve().parent
SEED = 20261220
def write_csv(name, header, rows):
    with open(ROOT/name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(header); w.writerows(rows)
def main():
    rng = random.Random(SEED)
    users = ["a.patel","j.okafor","m.reid","s.kowalski","t.barnes","l.chen","r.davis","k.ali"]
    ws = ["WS-101","WS-102","WS-103","WS-104","WS-105","WS-106"]
    # sign-in: 48 normal + planted + benign off-hours
    signin=[]; n=0
    for d in range(1,9):
        for u in users:
            n+=1
            signin.append([f"SI-{n:03d}", f"2026-11-{d:02d}T08:{rng.randint(0,59):02d}:00", u, ws[rng.randrange(len(ws))], "success", "internal"])
    # benign off-hours: helpdesk admin with maintenance ticket HD-07
    signin.append(["SI-049","2026-11-03T01:15:00","hd-admin","WS-103","success","internal"])
    signin.append(["SI-050","2026-11-03T01:40:00","hd-admin","WS-103","success","internal"])
    # planted vendor pattern: svc-repairs-vendor off-hours external
    for i,day in enumerate([4,5,6]):
        signin.append([f"SI-{51+i*2:03d}", f"2026-11-{day:02d}T02:1{i}:00","svc-repairs-vendor","WS-104","success","external"])
        signin.append([f"SI-{52+i*2:03d}", f"2026-11-{day:02d}T02:4{i}:00","svc-repairs-vendor","WS-104","success","external"])
    signin.append(["SI-057","2026-11-06T03:05:00","svc-repairs-vendor","WS-105","failure","external"])
    signin.append(["SI-058","2026-11-07T09:10:00","svc-repairs-vendor","WS-104","success","internal"])
    write_csv("signin.csv", ["event_id","timestamp","user","workstation","result","source_label"], signin)
    # mailbox audit: normal delegate + planted non-owner access
    mb=[]; n=0
    for d in range(1,9):
        for u in users[:4]:
            n+=1
            mb.append([f"MB-{n:03d}", f"2026-11-{d:02d}T10:{rng.randint(0,59):02d}:00", u, u, "read", "owner"])
    mb.append(["MB-033","2026-11-03T01:20:00","hd-admin","shared-helpdesk","read","delegate"])
    for i,day in enumerate([4,5,6]):
        mb.append([f"MB-{34+i*2:03d}", f"2026-11-{day:02d}T02:2{i}:00","svc-repairs-vendor","finance-shared","read","non-owner"])
        mb.append([f"MB-{35+i*2:03d}", f"2026-11-{day:02d}T02:5{i}:00","svc-repairs-vendor","repairs-inbox","export","non-owner"])
    write_csv("mailbox_audit.csv", ["event_id","timestamp","actor","mailbox","action","access_type"], mb)
    # endpoint
    ep=[]; n=0
    procs=["outlook.exe","chrome.exe","teams.exe","excel.exe","word.exe"]
    for d in range(1,9):
        for u in users[:3]:
            n+=1
            ep.append([f"EP-{n:03d}", f"2026-11-{d:02d}T11:{rng.randint(0,59):02d}:00", ws[rng.randrange(len(ws))], procs[rng.randrange(len(procs))], u])
    ep.append(["EP-025","2026-11-05T09:00:00","WS-102","patchtool.exe","hd-admin"])
    for i,day in enumerate([4,5,6]):
        ep.append([f"EP-{26+i:03d}", f"2026-11-{day:02d}T02:3{i}:00","WS-104","archive-export.exe","svc-repairs-vendor"])
    write_csv("endpoint.csv", ["event_id","timestamp","workstation","process","user"], ep)
    # helpdesk
    hd=[["HD-01","2026-11-02T09:00:00","a.patel","password-reset","closed"],
        ["HD-02","2026-11-02T10:00:00","j.okafor","printer","closed"],
        ["HD-03","2026-11-03T00:50:00","hd-admin","planned-maintenance-window","closed"],
        ["HD-04","2026-11-04T08:30:00","m.reid","mailbox-access-request","closed"],
        ["HD-05","2026-11-05T09:15:00","t.barnes","vpn","open"],
        ["HD-06","2026-11-06T08:00:00","l.chen","software-install","closed"],
        ["HD-07","2026-11-03T01:00:00","hd-admin","maintenance-ticket-for-overnight-patching","closed"],
        ["HD-08","2026-11-07T10:00:00","r.davis","password-reset","open"]]
    write_csv("helpdesk.csv", ["ticket_id","timestamp","requester","category","status"], hd)
    # DNS full list then 1-in-3 sampling
    full=[]
    domains=["mail.internal.example","files.internal.example","updates.example.org","cdn.example.org","telemetry-vendor.example.net","backup.example.org"]
    for i in range(60):
        full.append([f"DNS-{i+1:03d}", f"2026-11-{(i%8)+1:02d}T12:{i%60:02d}:00", ws[i%len(ws)], domains[i%len(domains)]])
    # planted lookups are at indices 30,31,32 in full list; sampling keeps multiples of 3 (0-based) so only some survive
    full[30]=["DNS-031","2026-11-04T02:25:00","WS-104","telemetry-vendor.example.net"]
    full[31]=["DNS-032","2026-11-05T02:25:00","WS-104","telemetry-vendor.example.net"]
    full[32]=["DNS-033","2026-11-06T02:25:00","WS-104","telemetry-vendor.example.net"]
    sampled=[r for idx,r in enumerate(full) if idx%3==0]
    write_csv("dns.csv", ["event_id","timestamp","workstation","query"], sampled)
    print(f"signin={len(signin)} mailbox={len(mb)} endpoint={len(ep)} helpdesk={len(hd)} dns_full={len(full)} dns_sampled={len(sampled)}")
if __name__=="__main__":
    main()
