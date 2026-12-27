'use strict';
(function(){
  const rows=Array.isArray(window.PORTFOLIO_EVIDENCE)?window.PORTFOLIO_EVIDENCE:[];
  const base='https://github.com/Nora33400/ai-systems-infrastructure-portfolio/';
  function href(path){return (path && path.endsWith('/') ? base+'tree/main/' : base+'blob/main/') + String(path||'');}
  function el(tag,content,className){const n=document.createElement(tag);if(content!==undefined)n.textContent=content;if(className)n.className=className;return n;}
  function a(path,text){const n=el('a',text);n.href=href(path);n.target='_blank';n.rel='noopener noreferrer';return n;}
  const cards=document.getElementById('catalogue-grid');
  const search=document.getElementById('project-search');
  const level=document.getElementById('project-filter');
  const counter=document.getElementById('catalogue-count');
  if(cards&&search&&level&&counter){
    function render(){
      const term=search.value.trim().toLocaleLowerCase('fr');
      const selected=level.value;
      const filtered=rows.filter(r=>{
        const matchText=[r[0],r[1],r[5]].join(' ').toLocaleLowerCase('fr').includes(term);
        const matchLevel=selected==='all'||(selected==='other'?!['P4','P3','P2'].some(x=>String(r[1]).startsWith(x)):String(r[1]).startsWith(selected));
        return matchText&&matchLevel;
      });
      const frag=document.createDocumentFragment();
      for(const row of filtered){
        const article=el('article',undefined,'card project-card');
        article.append(el('small',row[1]),el('h3',row[0]),el('p',row[5]));
        const links=el('div',undefined,'links');
        for(const [idx,name] of [[2,'Code'],[3,'Tests'],[4,'Documentation / preuve']])if(row[idx])links.append(a(row[idx],name));
        article.append(links);frag.append(article);
      }
      cards.replaceChildren(frag);
      counter.textContent=filtered.length+' projet(s) sur '+rows.length+' entrées publiques.';
      if(!filtered.length)cards.append(el('p','Aucune entrée correspondante. Essayez un autre filtre.'));
    }
    search.addEventListener('input',render);level.addEventListener('change',render);render();
  }
  const highlights=[
    {name:'AIONE / Forge',level:'P4-I · orchestration locale',description:'Orchestrer des composants locaux avec des contrats, tests et contrôles explicites. Une ligne de travail en Python et Node.js, documentée dans le dépôt.',limit:'Limite : les tests locaux ne prouvent pas un déploiement distribué.',path:'01_AIONE_FRACTALOS/README.md'},
    {name:'FractalOS',level:'P4-I · runtime expérimental',description:'Explorer un runtime local, des ordonnanceurs, la mémoire et une voie de démarrage de noyau x86_64 observée dans QEMU.',limit:'Limite : pas de système d’exploitation de production ni de validation matérielle générale.',path:'01_AIONE_FRACTALOS/README.md'},
    {name:'Flow Recovery',level:'P4-I · reprise contrôlée',description:'Tester détection d’incident, répétitions bornées, snapshots, contrôle de restauration et retour à un état valide.',limit:'Limite : démonstration avec workers logiques dans un processus.',path:'03_FLOW_RECOVERY_SYSTEM/README.md'},
    {name:'Benchmark IA locale',level:'P4-M · observation GPU',description:'Mesurer une exécution locale sur RTX 4060 : latence, débit, mémoire vidéo et garde-fous.',limit:'Limite : un modèle, quatre requêtes, une répétition : aucune généralisation.',path:'evidence/benchmarks/README.md'},
    {name:'Exigence → système',level:'P4-I · ingénierie traçable',description:'Relier directives et hypothèses aux contrats, implémentations TypeScript, tests et résultats vérifiables.',limit:'Limite : tranche publique sélectionnée, sans toutes les intégrations.',path:'05_REQUIREMENT_TO_SYSTEM_PIPELINE/README.md'}
  ];
  let slide=0;
  const title=document.getElementById('slide-title'),meta=document.getElementById('slide-meta'),text=document.getElementById('slide-text');
  const limit=document.getElementById('slide-limit'),link=document.getElementById('slide-link'),count=document.getElementById('slide-count'),symbol=document.getElementById('slide-symbol'),spot=document.getElementById('spotlight');
  function show(n){if(!title)return;slide=(n+highlights.length)%highlights.length;const s=highlights[slide];title.textContent=s.name;meta.textContent=s.level;text.textContent=s.description;limit.textContent=s.limit;link.href=href(s.path);count.textContent='Slide '+(slide+1)+' / '+highlights.length;symbol.textContent=String(slide+1).padStart(2,'0');}
  document.getElementById('slide-prev')?.addEventListener('click',()=>show(slide-1));
  document.getElementById('slide-next')?.addEventListener('click',()=>show(slide+1));
  spot?.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();show(slide+1);}else if(e.key==='ArrowLeft'){e.preventDefault();show(slide-1);}});
  show(0);
})();