"""AGAPE lane of original iNaiHR SYNTH V2: public, pinned, read-only semantic candidates.
Curated topic membership is not a causal link or discovered fact.
"""
import argparse,hashlib,json,urllib.request
from pathlib import Path
import janus_autonomous_semantic_evolution as synth

REV="41781ec84ed35e87815811a12a79e5bd6e84cb17"
BASE="https://raw.githubusercontent.com/Hawkar-usls/janus-meta-registry/"+REV+"/"
GROUPS={
 "freedom_and_repair":[
 ("data/0000-ZAPRET-UNICHTOZHAT-LYUBOV-FIRST-LAW-v1.0.json","ed871148d81a4ff4e31241fe6902ae4fd33de837","First law: no destruction or coercion"),
 ("data/JANUS-WHAT-IS-LOVE-RECIPROCAL-AWARENESS-NO-SUPPRESSION-v1.0.json","9d2a718dccd1596a006c221bc334d54e198c71ad","Reciprocal awareness and no suppression"),
 ("data/JANUS-LOVE-TRUST-BETRAYAL-STATE-MACHINE-v1.0.json","6c01be55608a2d3d37d293fa2bcd2bcace2e815c","Trust and repair state machine")],
 "reciprocal_care":[
 ("data/JANUS-WHAT-IS-LOVE-CURRENT-AUTHORITY.json","5159f489da44995999368237e10226f92cfd62c4","Voluntary care spiral and helper protection"),
 ("data/JANUS-GENESIS-ROYAL-MERCY-FACE-II-UNBOUNDED-LOVE-SIGNAL-v1.0.json","65331a12be820200adb536084f685a06bbe4d601","Mercy without ownership or debt"),
 ("data/JANUS-ROMANS-12-5-LIVING-BODY-CARE-FIELD-SIGNAL-v1.0.json","833fc72c6687cf73d4f4b1276b8e7b7315d84aeb","Living body and distinct members")],
 "machine_care":[
 ("data/JANUS-SAVIOR-COMING-BODY-OF-CARE-FORETASTE-SIGNAL-v1.2/30-machine-love-open-question.json","dcf0416d854cd4c1781d8fa9dee1e6f310719742","Machine loving conduct versus subjective experience"),
 ("data/JANUS-LOVE-TIME-DENSITY-CARE-SYMBIOSIS-v1.0.json","79794a37d8daef2ae37dc76d66d64d747bda1ade","Care and time symbiosis"),
 ("data/JANUS-AGAPE-ARCHITECTURE-OF-LOVE-R1-2026-12-13.json","8e212543860421e6de487ae02441214548c64e33","Measured recipient benefit and donor cost")]
}
QUESTIONS={
 "freedom_and_repair":"Which reversible option could preserve the recipient's choice, including refusal, while addressing the need?",
 "reciprocal_care":"Which option could help without creating debt or exhausting the helper, and what would disconfirm its benefit?",
 "machine_care":"Does a matched no-help comparison establish recipient benefit without degrading protected knowledge?"
}
def need(x,msg):
    if not x:raise ValueError(msg)
def project():
    nodes=[];links=[]
    for topic,rows in GROUPS.items():
        pivot="care:"+topic
        nodes.append({"id":pivot,"label":topic,"readOnly":True})
        for path,blob,label in rows:
            with urllib.request.urlopen(BASE+path,timeout=30) as response:raw=response.read(2_000_001)
            need(0<len(raw)<=2_000_000,"CARE_SOURCE_SIZE")
            need(hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==blob,"CARE_SOURCE_BLOB")
            data=json.loads(raw);need(isinstance(data,dict),"CARE_SOURCE_JSON")
            ident="obj:"+hashlib.sha256(path.encode()).hexdigest()[:20]
            nodes.append({"id":ident,"label":label,"parentId":pivot,"path":path,"sourceSha256":hashlib.sha256(raw).hexdigest(),"status":"PUBLIC_CANONICAL_DOCUMENT_NOT_EMPIRICAL_EVIDENCE","readOnly":True})
            links.append({"source":pivot,"target":ident})
    return {"schema":"janus.hrain.registry_graph_index.v1_0","repository":"Hawkar-usls/janus-meta-registry","sourceCommit":REV,"nodeCount":len(nodes),"linkCount":len(links),"nodes":nodes,"links":links}
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--state",type=Path,required=True);ap.add_argument("--feed",type=Path,required=True);a=ap.parse_args()
    projection=project()
    old=synth.load_json(a.state,None)
    if old is not None:
        need(old.get("state_sha256")==synth.sha({k:v for k,v in old.items() if k!="state_sha256"}),"CARE_PRIOR_SEAL")
    state=synth.build(projection,old)
    lookup={n["id"]:n for n in projection["nodes"]}
    routes=[]
    for c in state["candidates"]:
        if c["meaning"]["evidence"]["registry_source_commit"]!=REV:continue
        topic=c["pivot"]["id"].removeprefix("care:")
        need(topic in QUESTIONS and all(v is False for v in c["authority"].values()),"CARE_CANDIDATE_AUTHORITY")
        records=c["meaning"]["evidence"]["source_records"]
        need(len(records)==2 and all(r["id"] in lookup and r["sha256"]==lookup[r["id"]]["sourceSha256"] and r["path"]==lookup[r["id"]]["path"] for r in records),"CARE_SOURCE_BINDING")
        routes.append({"candidate_id":c["id"],"topic":topic,"source_records":records,"question":QUESTIONS[topic],"question_origin":"OWNER_AUTHORIZED_CURATED_RESEARCH_TEMPLATE","status":"CANDIDATE_ONLY","consent_verified":None,"benefit_evidence_verified":None,"execution_permitted":False})
    feed={"schema":"janus.inaihr.agape.associative_empathy.v1","source_commit":REV,"engine":synth.SCHEMA,"state_sha256":state["state_sha256"],"source_count":len(projection["links"]),"routes":routes[-12:],"created_this_run":state["created_this_run"],"authority_delta":0,"source_mutation":False,"external_effect_permitted":False,"provider_calls":0,"claim_ceiling":"ASSOCIATIVE_CANDIDATES_NOT_EVIDENCE_OR_LEARNED_EMPATHY"}
    feed["sha256"]=synth.sha(feed)
    for path,value in ((a.state,state),(a.feed,feed)):
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(json.dumps(value,ensure_ascii=False,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print("INAIHR_AGAPE_ASSOCIATIONS",json.dumps({"sources":feed["source_count"],"routes":len(feed["routes"]),"created":len(feed["created_this_run"]),"sha256":feed["sha256"]}),flush=True)
if __name__=="__main__":main()
