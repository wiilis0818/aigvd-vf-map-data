from pathlib import Path
import re, datetime, json, urllib.parse, urllib.request, urllib.error, time, traceback, hashlib
queries={'A': '("data curation" OR "data filtering" OR "data selection" OR "data annotation" OR "annotation guidelines" OR "dataset bias" OR "data governance" OR "training data" OR "data labeling" OR "data labelling" OR "annotator*" OR "dataset annotation" OR "data work") AND ("artificial intelligence" OR "AI system*" OR "AI model*" OR "machine learning" OR "generative AI" OR "GenAI" OR "foundation model*" OR "large language model*" OR "LLM" OR "LLMs" OR "frontier AI" OR "advanced AI" OR "language model*" OR "AI" OR "algorithmic system*") AND ("participation" OR "stakeholder participation" OR "stakeholder engagement" OR "participatory AI" OR "value-sensitive design" OR "standard-setting authority" OR "standard setting" OR "decision rights" OR "decision-making authority" OR "modification authority" OR "decision authority" OR "authority to modify" OR "contestability" OR "right to challenge" OR "correction mechanisms" OR "appeal mechanisms" OR "escalation pathways" OR "redress" OR "accountabilit*" OR "responsibility allocation" OR "human oversight" OR "AI auditing" OR "algorithmic auditing" OR "algorithmic accountability" OR "traceability" OR "provenance" OR "model lineage" OR "end-to-end AI auditing" OR "algorithmic supply chains" OR "AI lifecycle governance" OR "token participation" OR "tokenism" OR "stakeholder exclusion" OR "underrepresentation" OR "power relations" OR "governance" OR "regulation" OR "oversight" OR "audit*")', 'B': '("value alignment" OR "RLHF" OR "RLAIF" OR "constitutional AI" OR "preference aggregation" OR "reward modeling" OR "safety fine-tuning" OR "reinforcement learning from human feedback" OR "reinforcement learning from AI feedback" OR "direct preference optimization" OR "AI alignment" OR "model training" OR "pretraining" OR "pre-training" OR "post-training" OR "model evaluation" OR "human feedback" OR "preference setting" OR "safety alignment" OR "red teaming") AND ("artificial intelligence" OR "AI system*" OR "AI model*" OR "machine learning" OR "generative AI" OR "GenAI" OR "foundation model*" OR "large language model*" OR "LLM" OR "LLMs" OR "frontier AI" OR "advanced AI" OR "language model*" OR "AI" OR "algorithmic system*") AND ("participation" OR "stakeholder participation" OR "stakeholder engagement" OR "participatory AI" OR "value-sensitive design" OR "standard-setting authority" OR "standard setting" OR "decision rights" OR "decision-making authority" OR "modification authority" OR "decision authority" OR "authority to modify" OR "contestability" OR "right to challenge" OR "correction mechanisms" OR "appeal mechanisms" OR "escalation pathways" OR "redress" OR "accountabilit*" OR "responsibility allocation" OR "human oversight" OR "AI auditing" OR "algorithmic auditing" OR "algorithmic accountability" OR "traceability" OR "provenance" OR "model lineage" OR "end-to-end AI auditing" OR "algorithmic supply chains" OR "AI lifecycle governance" OR "token participation" OR "tokenism" OR "stakeholder exclusion" OR "underrepresentation" OR "power relations" OR "governance" OR "regulation" OR "oversight" OR "audit*")', 'C': '("model deployment" OR "policy configuration" OR "AI guardrails" OR "model updating" OR "continual learning" OR "value drift" OR "behavioral alignment" OR "model release" OR "model monitoring" OR "model revision" OR "post-deployment feedback" OR "deployment design" OR "organizational integration" OR "organisational integration" OR "system prompt*" OR "system rules" OR "system rule-setting") AND ("artificial intelligence" OR "AI system*" OR "AI model*" OR "machine learning" OR "generative AI" OR "GenAI" OR "foundation model*" OR "large language model*" OR "LLM" OR "LLMs" OR "frontier AI" OR "advanced AI" OR "language model*" OR "AI" OR "algorithmic system*") AND ("participation" OR "stakeholder participation" OR "stakeholder engagement" OR "participatory AI" OR "value-sensitive design" OR "standard-setting authority" OR "standard setting" OR "decision rights" OR "decision-making authority" OR "modification authority" OR "decision authority" OR "authority to modify" OR "contestability" OR "right to challenge" OR "correction mechanisms" OR "appeal mechanisms" OR "escalation pathways" OR "redress" OR "accountabilit*" OR "responsibility allocation" OR "human oversight" OR "AI auditing" OR "algorithmic auditing" OR "algorithmic accountability" OR "traceability" OR "provenance" OR "model lineage" OR "end-to-end AI auditing" OR "algorithmic supply chains" OR "AI lifecycle governance" OR "token participation" OR "tokenism" OR "stakeholder exclusion" OR "underrepresentation" OR "power relations" OR "governance" OR "regulation" OR "oversight" OR "audit*")', 'D': '("participatory AI" OR "decision rights" OR "decision authority" OR "contestability" OR "accountabilit*" OR "stakeholder participation" OR "value-sensitive design" OR "participat*" OR "public input") AND ("artificial intelligence" OR "AI system*" OR "AI model*" OR "machine learning" OR "generative AI" OR "GenAI" OR "foundation model*" OR "large language model*" OR "LLM" OR "LLMs" OR "frontier AI" OR "advanced AI" OR "language model*" OR "AI" OR "algorithmic system*") AND ("data selection" OR "data curation" OR "data filtering" OR "training data" OR "dataset bias" OR "data governance" OR "data annotation" OR "data labeling" OR "data labelling" OR "annotation guidelines" OR "annotator*" OR "model training" OR "pretraining" OR "pre-training" OR "post-training" OR "value alignment" OR "model evaluation" OR "human feedback" OR "preference setting" OR "preference aggregation" OR "reward modeling" OR "RLHF" OR "RLAIF" OR "reinforcement learning from human feedback" OR "reinforcement learning from AI feedback" OR "direct preference optimization" OR "safety fine-tuning" OR "red teaming" OR "constitutional AI" OR "safety alignment" OR "system prompt*" OR "system rules" OR "policy configuration" OR "AI guardrails" OR "system rule-setting" OR "model deployment" OR "deployment design" OR "organizational integration" OR "organisational integration" OR "model release" OR "model updating" OR "continual learning" OR "value drift" OR "behavioral alignment" OR "model monitoring" OR "post-deployment feedback" OR "model revision" OR "lifecycle" OR "life cycle" OR "pipeline" OR "AI design" OR "AI development" OR "dataset annotation" OR "data work" OR "AI alignment" OR "supply chain*")', 'E': '("AI lifecycle governance" OR "algorithmic supply chains" OR "end-to-end AI auditing" OR "model lineage" OR "provenance" OR "traceability") AND ("artificial intelligence" OR "AI system*" OR "AI model*" OR "machine learning" OR "generative AI" OR "GenAI" OR "foundation model*" OR "large language model*" OR "LLM" OR "LLMs" OR "frontier AI" OR "advanced AI" OR "language model*" OR "AI" OR "algorithmic system*") AND ("participation" OR "stakeholder participation" OR "stakeholder engagement" OR "participatory AI" OR "value-sensitive design" OR "standard-setting authority" OR "standard setting" OR "decision rights" OR "decision-making authority" OR "modification authority" OR "decision authority" OR "authority to modify" OR "contestability" OR "right to challenge" OR "correction mechanisms" OR "appeal mechanisms" OR "escalation pathways" OR "redress" OR "accountabilit*" OR "responsibility allocation" OR "human oversight" OR "algorithmic auditing" OR "algorithmic accountability" OR "token participation" OR "tokenism" OR "stakeholder exclusion" OR "underrepresentation" OR "power relations" OR "governance" OR "regulation" OR "oversight" OR "audit*")'}
scope="from_publication_date:2018-01-01,to_publication_date:2026-11-30,language:en"
out=Path.home()/"Downloads"/datetime.datetime.now().strftime("EXP001_Exact_%Y%m%d_%H%M%S_%f")
out.mkdir(parents=True)
print("Saving evidence to",out,flush=True)
def request(name, expression, expected, field="title_and_abstract.search.exact", attempt=1):
    time.sleep(2)
    expression = re.sub(r'"([A-Za-z]+[*])"', r'\1', expression)
    filename = name if attempt == 1 else name + "_try" + str(attempt)
    params={"filter":scope+","+field+":"+expression,"per_page":5,
            "select":"id,title,publication_date,language,abstract_inverted_index"}
    url="https://api.openalex.org/works?"+urllib.parse.urlencode(params)
    entry=dict(test=name,attempt=attempt,file=filename,expected=expected,url=url,bytes_in_url=len(url),time=datetime.datetime.now().astimezone().isoformat())
    try:
        with urllib.request.urlopen(url,timeout=35) as response:
            entry["status"]=response.status
            raw=response.read()
            (out/(filename+".json")).write_bytes(raw)
            data=json.loads(raw)
            entry.update(total=data["meta"]["count"],rows=len(data["results"]),cost=data["meta"].get("cost_usd"))
    except urllib.error.HTTPError as err:
        entry["status"]=err.code
        (out/(filename+".error")).write_bytes(err.read())
    except Exception as err:
        entry["error"]=str(err)
    with (out/"requests.jsonl").open("a",encoding="utf8") as stream:
        print(json.dumps(entry),file=stream)
    print(name,entry.get("status"),entry.get("total"),entry.get("error",""),flush=True)
    if entry.get("status")==429 and attempt<3:
        reason=json.loads((out/(filename+".error")).read_bytes())
        if reason.get("reason")=="broad_boolean_query":
            time.sleep(max(2,int(reason.get("retryAfter",1))))
            return request(name,expression,expected,field,attempt+1)
    return "error" not in entry and entry.get("status") in (200,400,414,422)
def main():
    (out/"plan.json").write_text(json.dumps(dict(version="EXP001 pilot 2 exact",workbook="203a9470326f358fea26bc1d51b93ce9b5c1f07b1342a01d9a1349b189add8d2",queries=queries,script=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),indent=2))
    tests=[
        ("prefix_plain",'"large language model"',"compare with star"),
        ("prefix_star",'"large language model*"',"compare with plain and truncated stem"),
        ("truncated",'"large language mod*"',"should include models if quoted prefix works"),
        ("truncated_plain",'"large language mod"',"control for truncated prefix"),
        ("ordered",'"data annotation"',"compare with loose"),
        ("loose",'"data" AND "annotation"',"count >= ordered"),
        ("title_only",'"data annotation"',"count <= ordered","title.search.exact"),
        ("abstract_only",'"data annotation"',"count <= ordered","abstract.search.exact"),
        ("cross",'"PRISMA 2020 statement" AND "methodology"',"inspect fields individually for cross-field evidence"),
        ("left",'"data annotation" AND "machine learning"',"subset of combined"),
        ("right",'"data annotation" AND "artificial intelligence"',"subset of combined"),
        ("both",'"data annotation" AND "machine learning" AND "artificial intelligence"',"intersection"),
        ("combined",'"data annotation" AND ("machine learning" OR "artificial intelligence")',"left + right - both")]
    tests = [(q,expr,"pilot only: check parsing, date, language and all required groups") for q,expr in queries.items()] + tests
    for test in tests:
        if not request(*test):
            print("Stopped early. See log.")
            break
        time.sleep(0.6)
if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
    input("Press Enter to close.")
