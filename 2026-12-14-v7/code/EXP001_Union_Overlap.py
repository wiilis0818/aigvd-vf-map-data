import datetime, itertools, json, hashlib, time, urllib.parse, urllib.request, urllib.error
from pathlib import Path
groups = {'A': '("data curation" OR "data filtering" OR "data selection" OR "data annotation" OR "annotation guidelines" OR "dataset bias" OR "data governance" OR "training data" OR "data labeling" OR "data labelling" OR annotator* OR "dataset annotation" OR "data work")', 'AI': '("artificial intelligence" OR "AI system*" OR "AI model*" OR "machine learning" OR "generative AI" OR "GenAI" OR "foundation model*" OR "large language model*" OR "LLM" OR "LLMs" OR "frontier AI" OR "advanced AI" OR "language model*" OR "AI" OR "algorithmic system*")', 'G': '("participation" OR "stakeholder participation" OR "stakeholder engagement" OR "participatory AI" OR "value-sensitive design" OR "standard-setting authority" OR "standard setting" OR "decision rights" OR "decision-making authority" OR "modification authority" OR "decision authority" OR "authority to modify" OR "contestability" OR "right to challenge" OR "correction mechanisms" OR "appeal mechanisms" OR "escalation pathways" OR "redress" OR accountabilit* OR "responsibility allocation" OR "human oversight" OR "AI auditing" OR "algorithmic auditing" OR "algorithmic accountability" OR "traceability" OR "provenance" OR "model lineage" OR "end-to-end AI auditing" OR "algorithmic supply chains" OR "AI lifecycle governance" OR "token participation" OR "tokenism" OR "stakeholder exclusion" OR "underrepresentation" OR "power relations" OR "governance" OR "regulation" OR "oversight" OR audit*)', 'B': '("value alignment" OR "RLHF" OR "RLAIF" OR "constitutional AI" OR "preference aggregation" OR "reward modeling" OR "safety fine-tuning" OR "reinforcement learning from human feedback" OR "reinforcement learning from AI feedback" OR "direct preference optimization" OR "AI alignment" OR "model training" OR "pretraining" OR "pre-training" OR "post-training" OR "model evaluation" OR "human feedback" OR "preference setting" OR "safety alignment" OR "red teaming")', 'C': '("model deployment" OR "policy configuration" OR "AI guardrails" OR "model updating" OR "continual learning" OR "value drift" OR "behavioral alignment" OR "model release" OR "model monitoring" OR "model revision" OR "post-deployment feedback" OR "deployment design" OR "organizational integration" OR "organisational integration" OR "system prompt*" OR "system rules" OR "system rule-setting")', 'D': '("participatory AI" OR "decision rights" OR "decision authority" OR "contestability" OR accountabilit* OR "stakeholder participation" OR "value-sensitive design" OR participat* OR "public input")', 'L': '("data selection" OR "data curation" OR "data filtering" OR "training data" OR "dataset bias" OR "data governance" OR "data annotation" OR "data labeling" OR "data labelling" OR "annotation guidelines" OR annotator* OR "model training" OR "pretraining" OR "pre-training" OR "post-training" OR "value alignment" OR "model evaluation" OR "human feedback" OR "preference setting" OR "preference aggregation" OR "reward modeling" OR "RLHF" OR "RLAIF" OR "reinforcement learning from human feedback" OR "reinforcement learning from AI feedback" OR "direct preference optimization" OR "safety fine-tuning" OR "red teaming" OR "constitutional AI" OR "safety alignment" OR "system prompt*" OR "system rules" OR "policy configuration" OR "AI guardrails" OR "system rule-setting" OR "model deployment" OR "deployment design" OR "organizational integration" OR "organisational integration" OR "model release" OR "model updating" OR "continual learning" OR "value drift" OR "behavioral alignment" OR "model monitoring" OR "post-deployment feedback" OR "model revision" OR "lifecycle" OR "life cycle" OR "pipeline" OR "AI design" OR "AI development" OR "dataset annotation" OR "data work" OR "AI alignment" OR "supply chain*")', 'E': '("AI lifecycle governance" OR "algorithmic supply chains" OR "end-to-end AI auditing" OR "model lineage" OR "provenance" OR "traceability")', 'G2': '("participation" OR "stakeholder participation" OR "stakeholder engagement" OR "participatory AI" OR "value-sensitive design" OR "standard-setting authority" OR "standard setting" OR "decision rights" OR "decision-making authority" OR "modification authority" OR "decision authority" OR "authority to modify" OR "contestability" OR "right to challenge" OR "correction mechanisms" OR "appeal mechanisms" OR "escalation pathways" OR "redress" OR accountabilit* OR "responsibility allocation" OR "human oversight" OR "algorithmic auditing" OR "algorithmic accountability" OR "token participation" OR "tokenism" OR "stakeholder exclusion" OR "underrepresentation" OR "power relations" OR "governance" OR "regulation" OR "oversight" OR audit*)'}
scope = 'from_publication_date:2018-01-01,to_publication_date:2026-11-30,language:en,title_and_abstract.search.exact:'
workbook_sha256 = '203a9470326f358fea26bc1d51b93ce9b5c1f07b1342a01d9a1349b189add8d2'
modules = {q:[q,"AI","G" if q in "ABC" else "L" if q=="D" else "G2"] for q in "ABCDE"}

def build(g):
    abc = "(" + " OR ".join(g[q] for q in "ABC") + ")"
    terms = [abc+" AND "+g["G"], g["D"]+" AND "+g["L"], g["E"]+" AND "+g["G2"]]
    union = g["AI"]+" AND ("+" OR ".join("("+t+")" for t in terms)+")"
    result={"ABCDE":union}
    for x,y in itertools.combinations(modules,2):
        required=dict.fromkeys(modules[x]+modules[y])
        result[x+y]=" AND ".join(g[k] for k in required)
    return result

def url(expr):
    return "https://api.openalex.org/works?"+urllib.parse.urlencode(dict(filter=scope+expr,per_page=1,select="id"))

def main():
    out=Path.home()/"Downloads"/datetime.datetime.now().strftime("EXP001_Counts_%Y%m%d_%H%M%S_%f")
    out.mkdir(parents=True)
    print("Saving to",out,flush=True)
    plan=build(groups)
    config=dict(expressions=plan,scope=scope,workbook_sha256=workbook_sha256,script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/"plan.json").write_text(json.dumps(config,indent=2),encoding="utf8")
    counts={}
    for label,expr in plan.items():
        if counts:
            time.sleep(2.1)
        address=url(expr)
        entry=dict(test=label,url=address,bytes_in_url=len(address),time=datetime.datetime.now().astimezone().isoformat())
        try:
            with urllib.request.urlopen(address,timeout=60) as response:
                raw=response.read()
                entry["status"]=response.status
                (out/(label+".json")).write_bytes(raw)
                data=json.loads(raw)
                count=data["meta"]["count"]
                if type(count)!=int or count<0 or len(data["results"])!=min(count,1):
                    raise ValueError("Unexpected count or page size")
                if label!="ABCDE" and count>counts["ABCDE"]:
                    raise ValueError("Intersection exceeds union")
                entry.update(count=count,cost=data["meta"].get("cost_usd"))
                counts[label]=count
        except urllib.error.HTTPError as error:
            entry.update(status=error.code,error=str(error))
            (out/(label+".error")).write_bytes(error.read())
        except Exception as error:
            entry["error"]=str(error)
        with (out/"requests.jsonl").open("a",encoding="utf8") as log:
            print(json.dumps(entry),file=log)
        print(label,entry.get("status"),entry.get("count"),entry.get("error",""),flush=True)
        if "error" in entry:
            break
    print("Complete" if len(counts)==11 else "Stopped early","- successful:",len(counts))
if __name__=="__main__":
    try:
        main()
    except Exception as error:
        print(error)
    input("Press Enter to close.")
