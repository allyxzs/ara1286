"""Trilingual web UI (EN default, PT, ES) — light-orange delay diagnosis:
diagnosis rail, planned-vs-actual bars, ranked recommendations."""
import json

I18N = {
    "en": {
        "title": "Commercial Project Consultant",
        "subtitle": "Where do your commercial projects actually lose time? Bottleneck stage, dominant delay cause and ranked fixes with estimated days saved.",
        "eyebrow": "ARA 1286 · delay diagnosis", "avgDelay": "Average delay",
        "totalWait": "Days lost waiting", "potentialSaving": "Potential saving",
        "avgEfficiency": "Average efficiency", "diagnosis": "Diagnosis by project",
        "recommendations": "Ranked recommendations", "worst": "Worst delay",
        "bottleneck": "Bottleneck", "cause": "Main cause", "loadDemo": "Load demo",
        "analyzeJson": "Diagnose JSON",
        "jsonPlaceholder": 'Paste {"projects":[...]} and diagnose — nothing leaves this machine.',
        "filterAll": "All", "planned": "Planned", "actual": "Actual", "delay": "Delay",
        "wait": "waiting", "rework": "rework", "efficiency": "Efficiency", "days": "days",
        "save": "save ~", "error": "Could not diagnose", "empty": "No projects at this severity",
        "privacy": "Local and private: runs only on 127.0.0.1, no account, no telemetry. Savings are heuristic estimates for discussion — they do not replace your own project review.",
        "sevHealthy": "Healthy", "sevWatch": "Watch", "sevDelayed": "Delayed", "sevCritical": "Critical",
        "stageDiscovery": "Discovery", "stageProposal": "Proposal", "stageDesign": "Design",
        "stageApproval": "Approval", "stageDelivery": "Delivery",
        "causeWaiting": "Waiting queues", "causeRework": "Rework", "causeApprovals": "Approvals",
        "causeBlocked": "Blocked tasks", "causeScope": "Scope changes",
        "causeOverload": "Team overload", "causeExecution": "Execution pace",
        "prioHigh": "high", "prioMedium": "medium", "prioLow": "low",
        "recParallelize": "Parallelize work stuck in waiting queues (SLA per queue)",
        "recQuality": "Add a quality gate before delivery to cut rework",
        "recFastTrack": "Fast-track approvals with a named approver and deadline",
        "recUnblocking": "Daily unblocking ritual for stalled tasks",
        "recScopeFreeze": "Freeze scope per milestone; batch changes",
        "recRebalance": "Rebalance team load or add capacity",
        "recSingleOwner": "Give the project a single owner to cut handoffs",
        "recSplit": "Split the bottleneck stage into smaller deliverables",
    },
    "pt": {
        "title": "Consultor de Projetos Comerciais",
        "subtitle": "Onde seus projetos comerciais realmente perdem tempo? Etapa gargalo, causa dominante do atraso e correções ranqueadas com economia estimada em dias.",
        "eyebrow": "ARA 1286 · diagnóstico de atrasos", "avgDelay": "Atraso médio",
        "totalWait": "Dias perdidos esperando", "potentialSaving": "Economia potencial",
        "avgEfficiency": "Eficiência média", "diagnosis": "Diagnóstico por projeto",
        "recommendations": "Recomendações ranqueadas", "worst": "Maior atraso",
        "bottleneck": "Gargalo", "cause": "Causa principal", "loadDemo": "Carregar demo",
        "analyzeJson": "Diagnosticar JSON",
        "jsonPlaceholder": 'Cole {"projects":[...]} e diagnostique — nada sai desta máquina.',
        "filterAll": "Todos", "planned": "Planejado", "actual": "Real", "delay": "Atraso",
        "wait": "espera", "rework": "retrabalho", "efficiency": "Eficiência", "days": "dias",
        "save": "economia ~", "error": "Não foi possível diagnosticar", "empty": "Nenhum projeto nesta severidade",
        "privacy": "Local e privado: roda só em 127.0.0.1, sem conta e sem telemetria. As economias são estimativas heurísticas para discussão — não substituem sua própria revisão de projeto.",
        "sevHealthy": "Saudável", "sevWatch": "Observar", "sevDelayed": "Atrasado", "sevCritical": "Crítico",
        "stageDiscovery": "Descoberta", "stageProposal": "Proposta", "stageDesign": "Desenho",
        "stageApproval": "Aprovação", "stageDelivery": "Entrega",
        "causeWaiting": "Filas de espera", "causeRework": "Retrabalho", "causeApprovals": "Aprovações",
        "causeBlocked": "Tarefas bloqueadas", "causeScope": "Mudanças de escopo",
        "causeOverload": "Sobrecarga da equipe", "causeExecution": "Ritmo de execução",
        "prioHigh": "alta", "prioMedium": "média", "prioLow": "baixa",
        "recParallelize": "Paralelizar o trabalho preso em filas de espera (SLA por fila)",
        "recQuality": "Portão de qualidade antes da entrega para cortar retrabalho",
        "recFastTrack": "Aprovações rápidas com aprovador nomeado e prazo",
        "recUnblocking": "Ritual diário de desbloqueio das tarefas paradas",
        "recScopeFreeze": "Congelar escopo por marco; agrupar mudanças",
        "recRebalance": "Rebalancear a carga da equipe ou adicionar capacidade",
        "recSingleOwner": "Um único dono do projeto para cortar repasses",
        "recSplit": "Dividir a etapa gargalo em entregas menores",
    },
    "es": {
        "title": "Consultor de Proyectos Comerciales",
        "subtitle": "¿Dónde pierden tiempo de verdad tus proyectos comerciales? Etapa cuello de botella, causa dominante del retraso y correcciones ordenadas con ahorro estimado en días.",
        "eyebrow": "ARA 1286 · diagnóstico de retrasos", "avgDelay": "Retraso medio",
        "totalWait": "Días perdidos esperando", "potentialSaving": "Ahorro potencial",
        "avgEfficiency": "Eficiencia media", "diagnosis": "Diagnóstico por proyecto",
        "recommendations": "Recomendaciones ordenadas", "worst": "Mayor retraso",
        "bottleneck": "Cuello de botella", "cause": "Causa principal", "loadDemo": "Cargar demo",
        "analyzeJson": "Diagnosticar JSON",
        "jsonPlaceholder": 'Pega {"projects":[...]} y diagnostica — nada sale de esta máquina.',
        "filterAll": "Todos", "planned": "Planificado", "actual": "Real", "delay": "Retraso",
        "wait": "espera", "rework": "retrabajo", "efficiency": "Eficiencia", "days": "días",
        "save": "ahorro ~", "error": "No se pudo diagnosticar", "empty": "Ningún proyecto con esta severidad",
        "privacy": "Local y privado: funciona solo en 127.0.0.1, sin cuenta y sin telemetría. Los ahorros son estimaciones heurísticas para discutir — no sustituyen tu propia revisión del proyecto.",
        "sevHealthy": "Saludable", "sevWatch": "Observar", "sevDelayed": "Retrasado", "sevCritical": "Crítico",
        "stageDiscovery": "Descubrimiento", "stageProposal": "Propuesta", "stageDesign": "Diseño",
        "stageApproval": "Aprobación", "stageDelivery": "Entrega",
        "causeWaiting": "Colas de espera", "causeRework": "Retrabajo", "causeApprovals": "Aprobaciones",
        "causeBlocked": "Tareas bloqueadas", "causeScope": "Cambios de alcance",
        "causeOverload": "Sobrecarga del equipo", "causeExecution": "Ritmo de ejecución",
        "prioHigh": "alta", "prioMedium": "media", "prioLow": "baja",
        "recParallelize": "Paralelizar el trabajo atrapado en colas de espera (SLA por cola)",
        "recQuality": "Puerta de calidad antes de la entrega para recortar el retrabajo",
        "recFastTrack": "Aprobaciones rápidas con aprobador nombrado y plazo",
        "recUnblocking": "Ritual diario de desbloqueo de tareas paradas",
        "recScopeFreeze": "Congelar el alcance por hito; agrupar cambios",
        "recRebalance": "Reequilibrar la carga del equipo o añadir capacidad",
        "recSingleOwner": "Un único dueño del proyecto para recortar traspasos",
        "recSplit": "Dividir la etapa cuello de botella en entregas menores",
    },
}

_TEMPLATE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1286 · Commercial Project Consultant</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;color:#fff7ed;
background:radial-gradient(880px 460px at 90% -10%,#5a3410 0,transparent 60%),radial-gradient(680px 420px at -10% 110%,#3d2410 0,transparent 55%),#17100a;min-height:100vh}
.wrap{max-width:1220px;margin:0 auto;padding:22px 18px 40px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:flex-start;justify-content:space-between}
.eyebrow{letter-spacing:.16em;text-transform:uppercase;font-size:11px;color:#fdba74}
h1{margin:4px 0 6px;font-size:clamp(28px,4.5vw,44px);background:linear-gradient(92deg,#fff7ed,#fdba74 55%,#fb923c);-webkit-background-clip:text;background-clip:text;color:transparent}
.sub{color:#e3c9ab;max-width:640px;line-height:1.5;margin:0}
.langs{display:flex;gap:6px;background:rgba(253,186,116,.1);border:1px solid rgba(253,186,116,.3);padding:5px;border-radius:999px;backdrop-filter:blur(8px)}
.langs button{border:0;background:transparent;color:#fed7aa;padding:7px 14px;border-radius:999px;cursor:pointer;font-weight:700}
.langs button.on{background:linear-gradient(120deg,#ffedd5,#fdba74);color:#431407}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:14px;margin:22px 0}
.kpi{background:linear-gradient(160deg,rgba(255,237,213,.12),rgba(251,146,60,.05));border:1px solid rgba(253,186,116,.3);border-radius:20px;padding:16px 18px;backdrop-filter:blur(10px);box-shadow:0 14px 34px rgba(0,0,0,.4)}
.kpi small{color:#d8b48f;text-transform:uppercase;letter-spacing:.1em;font-size:11px}
.kpi b{display:block;font-size:32px;margin-top:4px;color:#fff7ed}.kpi span{color:#fdba74;font-size:13px}
.kpi.hero b{font-size:40px;background:linear-gradient(90deg,#fff,#fb923c);-webkit-background-clip:text;background-clip:text;color:transparent}
.bar-row{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;margin:6px 0 14px}
h2{font-size:19px;margin:0}
.pills{display:flex;flex-wrap:wrap;gap:7px}
.pills button{border:1px solid rgba(253,186,116,.4);background:rgba(58,36,16,.65);color:#fed7aa;border-radius:999px;padding:7px 14px;cursor:pointer;font-weight:600}
.pills button.on{background:#fb923c;color:#431407;border-color:#fb923c}
.grid{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(280px,1fr);gap:16px;align-items:start}
@media(max-width:900px){.grid{grid-template-columns:1fr}}
.card{background:linear-gradient(165deg,rgba(255,247,237,.1),rgba(251,146,60,.05));border:1px solid rgba(253,211,170,.28);border-left:4px solid #fdba74;border-radius:18px;padding:15px 17px;margin-bottom:13px;backdrop-filter:blur(8px)}
.card.healthy{border-left-color:#6ee7b7}.card.watch{border-left-color:#fde68a}.card.delayed{border-left-color:#fdba74}.card.critical{border-left-color:#f87171}
.card .id{font-size:11px;color:#fdba74;letter-spacing:.08em}
.card h3{margin:3px 0 2px;font-size:17px}.meta{color:#e3c9ab;font-size:12.5px;line-height:1.55}
.chip{display:inline-block;padding:2px 10px;border-radius:999px;font-size:11px;font-weight:800;background:rgba(251,146,60,.18);color:#ffedd5}
.chip.healthy{background:rgba(110,231,183,.16);color:#a7f3d0}.chip.critical{background:rgba(248,113,113,.18);color:#fecaca}
.bars{margin:12px 0 4px;display:grid;gap:6px}
.barrow{display:grid;grid-template-columns:74px 1fr 86px;gap:9px;align-items:center;font-size:12px;color:#d8b48f}
.track{height:10px;border-radius:99px;background:rgba(253,186,116,.14);overflow:hidden}
.fill{height:100%;border-radius:99px}.fill.planned{background:linear-gradient(90deg,#e7d8c4,#fff7ed)}
.fill.actual{background:linear-gradient(90deg,#f97316,#fdba74)}
.diag{margin-top:9px;font-size:13px;line-height:1.6;color:#ffedd5}
.panel{background:rgba(38,24,12,.72);border:1px solid rgba(253,186,116,.25);border-radius:20px;padding:16px}
.rec{display:flex;gap:11px;padding:11px 0;border-bottom:1px solid rgba(253,186,116,.14)}
.rec:last-child{border-bottom:0}
.rank{flex:0 0 30px;height:30px;border-radius:50%;display:grid;place-items:center;font-weight:900;background:linear-gradient(140deg,#ffedd5,#fb923c);color:#431407}
.rec b{font-size:13.5px;line-height:1.45;display:block}
.rec span{color:#d8b48f;font-size:12px}
.json{margin-top:18px}
textarea{width:100%;min-height:96px;border-radius:14px;border:1px solid rgba(253,186,116,.32);background:#1d1208;color:#fff7ed;padding:12px;font-family:ui-monospace,monospace}
.actions{display:flex;flex-wrap:wrap;gap:9px;margin-top:11px}
.actions button{border:0;border-radius:999px;padding:10px 18px;font-weight:800;cursor:pointer;background:linear-gradient(120deg,#ffedd5,#fb923c);color:#431407}
.actions button.ghost{background:rgba(251,146,60,.14);color:#fed7aa;border:1px solid rgba(253,186,116,.45)}
#msg{color:#fca5a5;margin-top:9px;min-height:18px}
.empty{color:#b98d5f;padding:10px 2px}
footer{color:#b98d5f;font-size:13px;line-height:1.6;margin-top:22px}
</style></head><body><div class="wrap">
<header><div><div class="eyebrow" data-i="eyebrow"></div><h1 data-i="title"></h1><p class="sub" data-i="subtitle"></p></div>
<nav class="langs" aria-label="Language">
<button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<section class="kpis" id="kpis"></section>
<div class="bar-row"><h2 data-i="diagnosis"></h2><div class="pills" id="filters"></div></div>
<div class="grid"><main id="cards"></main>
<aside class="panel"><h2 data-i="recommendations"></h2><div id="recs"></div></aside></div>
<section class="panel json"><textarea id="json" spellcheck="false"></textarea>
<div class="actions"><button id="analyze" data-i="analyzeJson"></button>
<button id="demo" class="ghost" data-i="loadDemo"></button></div><div id="msg"></div></section>
<footer data-i="privacy"></footer></div>
<script>
const I18N=__I18N__;
const SEV_KEY={healthy:"sevHealthy",watch:"sevWatch",delayed:"sevDelayed",critical:"sevCritical"};
const STAGE_KEY={discovery:"stageDiscovery",proposal:"stageProposal",design:"stageDesign",approval:"stageApproval",delivery:"stageDelivery"};
const CAUSE_KEY={waiting:"causeWaiting",rework:"causeRework",approvals:"causeApprovals",blocked:"causeBlocked",scope:"causeScope",overload:"causeOverload",execution:"causeExecution"};
const REC_KEY={"parallelize-waiting":"recParallelize","quality-gate":"recQuality","fast-track-approvals":"recFastTrack","daily-unblocking":"recUnblocking","scope-freeze":"recScopeFreeze","rebalance-load":"recRebalance","single-owner":"recSingleOwner","split-bottleneck-stage":"recSplit"};
const PRIO_KEY={high:"prioHigh",medium:"prioMedium",low:"prioLow"};
let lang=localStorage.getItem("ara1286-lang")||"en"; if(!I18N[lang])lang="en";
let data=null, filter="all";
const t=k=>I18N[lang][k]||k;
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const stageName=n=>STAGE_KEY[n]?t(STAGE_KEY[n]):n;
function applyLang(){
  document.documentElement.lang=lang==="pt"?"pt-BR":lang;
  document.querySelectorAll("[data-i]").forEach(el=>el.textContent=t(el.dataset.i));
  document.getElementById("json").placeholder=t("jsonPlaceholder");
  document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
  render();
}
function render(){
  if(!data)return; const s=data.summary;
  const kpi=(label,val,sub,hero)=>'<div class="kpi'+(hero?" hero":"")+'"><small>'+esc(label)+'</small><b>'+esc(val)+'</b><span>'+esc(sub)+'</span></div>';
  document.getElementById("kpis").innerHTML=
    kpi(t("avgDelay"),"+"+s.averageDelayPct+"%",t("worst")+": "+s.worstProjectId,true)+
    kpi(t("totalWait"),s.totalWaitDays+" "+t("days"),t("rework")+": "+s.totalReworkDays+" "+t("days"))+
    kpi(t("potentialSaving"),"~"+s.potentialSavingDays+" "+t("days"),t("bottleneck")+": "+stageName(s.mostCommonBottleneck))+
    kpi(t("avgEfficiency"),s.averageEfficiency+"/100",s.projectCount+" · "+Object.entries(s.severityCounts).map(([k,v])=>t(SEV_KEY[k])+" "+v).join(" · "));
  const filters=["all","healthy","watch","delayed","critical"];
  document.getElementById("filters").innerHTML=filters.map(f=>
    '<button data-f="'+f+'" class="'+(filter===f?"on":"")+'">'+esc(f==="all"?t("filterAll"):t(SEV_KEY[f]))+'</button>').join("");
  document.querySelectorAll("[data-f]").forEach(b=>b.onclick=()=>{filter=b.dataset.f;render();});
  const maxDays=Math.max(...data.projects.map(p=>p.actualDays),1);
  const shown=data.projects.filter(p=>filter==="all"||p.severity===filter);
  document.getElementById("cards").innerHTML=shown.length?shown.map(p=>card(p,maxDays)).join("")
    :'<div class="empty">'+esc(t("empty"))+'</div>';
  document.getElementById("recs").innerHTML=data.recommendations.slice(0,8).map((r,i)=>
    '<div class="rec"><div class="rank">'+(i+1)+'</div><div><b>'+esc(t(REC_KEY[r.code]||r.code))+'</b>'+
    '<span>'+esc(r.projectId)+" · "+esc(t("save"))+r.estimatedDaysSaved+" "+esc(t("days"))+" · "+esc(t(PRIO_KEY[r.priority]))+'</span></div></div>').join("");
}
function card(p,maxDays){
  const bar=(label,val,cls)=>'<div class="barrow"><span>'+esc(label)+'</span><div class="track"><div class="fill '+cls+
    '" style="width:'+Math.min(100,val/maxDays*100)+'%"></div></div><span>'+val+" "+esc(t("days"))+'</span></div>';
  return '<article class="card '+p.severity+'"><div class="id">'+esc(p.id)+'</div><h3>'+esc(p.name)+
  ' <span class="chip '+p.severity+'">'+esc(t(SEV_KEY[p.severity]))+'</span></h3>'+
  '<div class="meta">'+esc(p.client||"—")+" · "+esc(t("efficiency"))+": "+p.efficiency+"/100</div>"+
  '<div class="bars">'+bar(t("planned"),p.plannedDays,"planned")+bar(t("actual"),p.actualDays,"actual")+'</div>'+
  '<div class="diag">'+esc(t("delay"))+": <b>+"+p.delayDays+" "+esc(t("days"))+" ("+p.delayPct+'%)</b> · '+
  esc(t("wait"))+": "+p.waitDays+" "+esc(t("days"))+" ("+p.waitSharePct+'%) · '+
  esc(t("rework"))+": "+p.reworkDays+" "+esc(t("days"))+'<br>'+
  esc(t("bottleneck"))+": <b>"+esc(stageName(p.bottleneckStage))+'</b> · '+
  esc(t("cause"))+": <b>"+esc(t(CAUSE_KEY[p.primaryCause]||p.primaryCause))+'</b></div></article>';
}
async function load(url,opts){
  const r=await fetch(url,opts); const j=await r.json();
  if(!r.ok)throw new Error(j.error||r.status); data=j;
  document.getElementById("msg").textContent=""; render();
}
function msg(e){document.getElementById("msg").textContent=t("error")+": "+e.message;}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{
  lang=b.dataset.lang; localStorage.setItem("ara1286-lang",lang); applyLang();});
document.getElementById("demo").onclick=()=>load("/api/demo").catch(msg);
document.getElementById("analyze").onclick=()=>{
  try{const body=JSON.parse(document.getElementById("json").value);
    load("/api/diagnose",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify(body)}).catch(msg);
  }catch(e){msg(e);}
};
applyLang(); load("/api/demo").catch(msg);
</script></body></html>
"""

PAGE = _TEMPLATE.replace("__I18N__", json.dumps(I18N, ensure_ascii=False))
