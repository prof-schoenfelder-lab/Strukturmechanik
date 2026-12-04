---
icon: material/link-variant
hide:
  - toc
sektion: Kontakte
title: Bauteile verbinden
order: 10
kurz: Share Topology oder Kontakt, und welche Kontaktarten es gibt
thumb: images/Verbindungen.excalidraw.png
---

# :material-link-variant: Bauteile verbinden

Bisher waren Ihre Bauteile für die Rechnung immer ein Stück: In SpaceClaim war `Share Topology` eingeschaltet. Jetzt schalten Sie das aus. Was sich dadurch ändert, zeigt die Grafik.

<!-- share-topology-schalter:start -->
<div class="p5st">
<style>
.p5st{max-width:780px;margin:1em auto;text-align:center}
.p5st input{position:absolute;opacity:0;pointer-events:none}
.p5st-schalter{display:flex;gap:1.2em;justify-content:center;flex-wrap:wrap;margin-bottom:.4em}
.p5st-schalter label{display:inline-flex;align-items:center;gap:.5em;cursor:pointer;padding:.35em .8em;border:1px solid #E2E8EC;border-radius:6px;background:#F2F6F9;color:#022541;font-weight:600;user-select:none}
.p5st-knopf{position:relative;width:38px;height:20px;border-radius:10px;background:#BEC3C6;transition:background .2s}
.p5st-knopf::after{content:"";position:absolute;top:2px;left:2px;width:16px;height:16px;border-radius:50%;background:#fff;transition:left .2s}
#p5st-topo:checked~.p5st-schalter label[for=p5st-topo] .p5st-knopf,#p5st-kont:checked~.p5st-schalter label[for=p5st-kont] .p5st-knopf{background:#009EE3}
#p5st-topo:checked~.p5st-schalter label[for=p5st-topo] .p5st-knopf::after,#p5st-kont:checked~.p5st-schalter label[for=p5st-kont] .p5st-knopf::after{left:20px}
#p5st-topo:focus-visible~.p5st-schalter label[for=p5st-topo],#p5st-kont:focus-visible~.p5st-schalter label[for=p5st-kont]{outline:2px solid #009EE3}
#p5st-topo:checked~.p5st-schalter label[for=p5st-kont]{opacity:.4;pointer-events:none}
.p5st-schalter{margin-top:3.2em}
.p5st-schalter label{position:relative}
.p5st-los{position:absolute;left:-7.5em;bottom:calc(100% + 6px);white-space:nowrap;color:#7A858B;font-weight:400;font-style:italic}
.p5st-los svg{vertical-align:bottom;margin-left:.2em}
#p5st-topo:not(:checked)~.p5st-schalter .p5st-los{visibility:hidden}
.p5st-los2{left:.4em;visibility:hidden}
.p5st-los2 svg{margin:0 .2em 0 0}
#p5st-topo:not(:checked)~#p5st-kont:not(:checked)~.p5st-schalter .p5st-los2{visibility:visible}
#p5st-topo:not(:checked)~#p5st-kont:not(:checked)~.p5st-schalter label[for=p5st-kont]{animation:p5st-puls 1.6s infinite;border-color:#009EE3}
@keyframes p5st-puls{0%{box-shadow:0 0 0 0 rgba(0,158,227,.55)}70%{box-shadow:0 0 0 10px rgba(0,158,227,0)}100%{box-shadow:0 0 0 0 rgba(0,158,227,0)}}
#p5st-topo:checked~.p5st-schalter label[for=p5st-topo]{animation:p5st-puls 1.6s infinite;border-color:#009EE3}
.p5st svg{max-width:100%;height:auto}
.p5st-text{margin:.2em 0 0;min-height:3em}
.p5st-text span{display:none}
#p5st-topo:checked~svg .p5st-b,#p5st-topo:checked~svg .p5st-c,#p5st-topo:not(:checked)~svg .p5st-a,#p5st-topo:not(:checked)~#p5st-kont:checked~svg .p5st-b,#p5st-topo:not(:checked)~#p5st-kont:not(:checked)~svg .p5st-c{display:none}
#p5st-topo:checked~.p5st-text .p5st-ta,#p5st-topo:not(:checked)~#p5st-kont:not(:checked)~.p5st-text .p5st-tb,#p5st-topo:not(:checked)~#p5st-kont:checked~.p5st-text .p5st-tc{display:inline}
</style>
<input type="checkbox" id="p5st-topo" checked>
<input type="checkbox" id="p5st-kont">
<div class="p5st-schalter">
<label for="p5st-topo"><span class="p5st-los">Zum Ausprobieren hier klicken<svg viewBox="0 0 34 30" width="34" height="30"><path d="M3,8 Q24,6 23,22" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round"/><path d="M18,19 L23,27 L28,19 z" fill="#7A858B"/></svg></span><span class="p5st-knopf"></span>Share Topology (SpaceClaim)</label>
<label for="p5st-kont"><span class="p5st-los p5st-los2"><svg viewBox="0 0 34 30" width="34" height="30" style="transform:scaleX(-1)"><path d="M3,8 Q24,6 23,22" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round"/><path d="M18,19 L23,27 L28,19 z" fill="#7A858B"/></svg>Jetzt den Kontakt einschalten</span><span class="p5st-knopf"></span>Kontakt (Mechanical)</label>
</div>
<svg viewBox="0 0 780 340" width="780" role="img" aria-label="Flansch mit Schraube unter Zug an der Rohrwand. Mit Share Topology: ein Netz mit gemeinsamen Knoten, die Fuge bleibt zu. Ohne Share Topology und ohne Kontakt: Die Fuge geht an der Rohrwand auf, am äußeren Rand durchdringen sich die Flansche. Ohne Share Topology mit Kontakt: Die Fuge geht auf, am äußeren Rand drücken die Flansche aufeinander.">
<defs><marker id="p5stpf" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker>
<marker id="p5sthw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif">
<g class="p5st-a"><g transform="translate(0 170)"><g><animateTransform attributeName="transform" type="scale" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="1 1;1 1;1 1.06;1 1.06;1 1"/><g transform="translate(0 -170)">
<polygon points="150,170 560,170 560,126 186,126 186,56 150,56" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
<line x1="201.2" y1="170" x2="201.2" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="252.5" y1="170" x2="252.5" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="303.8" y1="170" x2="303.8" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="355.0" y1="170" x2="355.0" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="406.2" y1="170" x2="406.2" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="457.5" y1="170" x2="457.5" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="508.8" y1="170" x2="508.8" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="148" x2="560" y2="148" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="102" x2="186" y2="102" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="79" x2="186" y2="79" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="126" x2="186" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="168" y1="50" x2="168" y2="16" stroke="#E53009" stroke-width="3" marker-end="url(#p5stpf)"/>
<text x="182" y="36" fill="#E53009" font-size="17">Zug</text>
<polygon points="150,170 560,170 560,214 186,214 186,284 150,284" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<line x1="201.2" y1="170" x2="201.2" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="252.5" y1="170" x2="252.5" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="303.8" y1="170" x2="303.8" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="355.0" y1="170" x2="355.0" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="406.2" y1="170" x2="406.2" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="457.5" y1="170" x2="457.5" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="508.8" y1="170" x2="508.8" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="192" x2="560" y2="192" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="237" x2="186" y2="237" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="260" x2="186" y2="260" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="214" x2="186" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="168" y1="290" x2="168" y2="324" stroke="#E53009" stroke-width="3" marker-end="url(#p5stpf)"/>
<text x="182" y="316" fill="#E53009" font-size="17">Zug</text><polygon points="434.0,126.0 446.0,126.0 446.0,214.0 434.0,214.0" fill="#004699"/><rect x="420" y="112" width="40" height="14" rx="2" fill="#004699"/><line x1="431" y1="112" x2="431" y2="126" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="449" y1="112" x2="449" y2="126" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="421" y1="126" x2="459" y2="126" stroke="#00964E" stroke-width="5" stroke-linecap="round"/><rect x="420" y="214" width="40" height="14" rx="2" fill="#004699"/><line x1="431" y1="214" x2="431" y2="228" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="449" y1="214" x2="449" y2="228" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="421" y1="214" x2="459" y2="214" stroke="#00964E" stroke-width="5" stroke-linecap="round"/>
</g><circle cx="150.0" cy="0" r="4.5" fill="#2E3639"/>
<circle cx="201.2" cy="0" r="4.5" fill="#2E3639"/>
<circle cx="252.5" cy="0" r="4.5" fill="#2E3639"/>
<circle cx="303.8" cy="0" r="4.5" fill="#2E3639"/>
<circle cx="355.0" cy="0" r="4.5" fill="#2E3639"/>
<circle cx="406.2" cy="0" r="4.5" fill="#2E3639"/>
<circle cx="457.5" cy="0" r="4.5" fill="#2E3639"/>
<circle cx="508.8" cy="0" r="4.5" fill="#2E3639"/>
<circle cx="560.0" cy="0" r="4.5" fill="#2E3639"/></g></g></g>
<g class="p5st-b"><g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 440 170;0 440 170;-4 440 170;-4 440 170;0 440 170"/>
<polygon points="150,170 560,170 560,214 186,214 186,284 150,284" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<line x1="218.3" y1="170" x2="218.3" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="286.7" y1="170" x2="286.7" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="355.0" y1="170" x2="355.0" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="423.3" y1="170" x2="423.3" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="491.7" y1="170" x2="491.7" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="192" x2="560" y2="192" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="237" x2="186" y2="237" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="260" x2="186" y2="260" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="214" x2="186" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<circle cx="150.0" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="218.3" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="286.7" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="355.0" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="423.3" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="491.7" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="560.0" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<line x1="168" y1="290" x2="168" y2="324" stroke="#E53009" stroke-width="3" marker-end="url(#p5stpf)"/>
<text x="182" y="316" fill="#E53009" font-size="17">Zug</text></g>
<g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 440 170;0 440 170;4 440 170;4 440 170;0 440 170"/>
<polygon points="150,170 560,170 560,126 186,126 186,56 150,56" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
<line x1="201.2" y1="170" x2="201.2" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="252.5" y1="170" x2="252.5" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="303.8" y1="170" x2="303.8" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="355.0" y1="170" x2="355.0" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="406.2" y1="170" x2="406.2" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="457.5" y1="170" x2="457.5" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="508.8" y1="170" x2="508.8" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="148" x2="560" y2="148" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="102" x2="186" y2="102" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="79" x2="186" y2="79" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="126" x2="186" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<circle cx="150.0" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="201.2" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="252.5" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="303.8" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="355.0" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="406.2" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="457.5" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="508.8" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="560.0" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<line x1="168" y1="50" x2="168" y2="16" stroke="#E53009" stroke-width="3" marker-end="url(#p5stpf)"/>
<text x="182" y="36" fill="#E53009" font-size="17">Zug</text></g>
<polygon points="448,170 560,170 560,170" fill="#E53009" opacity="0.85"><animate attributeName="points" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="448,170 560,170.0 560,170.0;448,170 560,170.0 560,170.0;448,170 560,161.6 560,178.4;448,170 560,161.6 560,178.4;448,170 560,170.0 560,170.0"/></polygon>
<polygon points="434.0,126.0 446.0,126.0 446.0,214.0 434.0,214.0" fill="#004699"><animate attributeName="points" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="434.0,126.0 446.0,126.0 446.0,214.0 434.0,214.0;434.0,126.0 446.0,126.0 446.0,214.0 434.0,214.0;437.1,125.7 449.1,126.5 449.1,213.5 437.1,214.3;437.1,125.7 449.1,126.5 449.1,213.5 437.1,214.3;434.0,126.0 446.0,126.0 446.0,214.0 434.0,214.0"/></polygon><g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 440 170;0 440 170;-4 440 170;-4 440 170;0 440 170"/><rect x="420" y="214" width="40" height="14" rx="2" fill="#004699"/><line x1="431" y1="214" x2="431" y2="228" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="449" y1="214" x2="449" y2="228" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="421" y1="214" x2="459" y2="214" stroke="#00964E" stroke-width="5" stroke-linecap="round"/></g><g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 440 170;0 440 170;4 440 170;4 440 170;0 440 170"/><rect x="420" y="112" width="40" height="14" rx="2" fill="#004699"/><line x1="431" y1="112" x2="431" y2="126" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="449" y1="112" x2="449" y2="126" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="421" y1="126" x2="459" y2="126" stroke="#00964E" stroke-width="5" stroke-linecap="round"/></g><g fill="#7A858B" font-size="16" font-style="italic" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0;0;1;1;0"/><text x="604" y="128">Hier durchdringen</text><text x="604" y="147">sich die Flansche</text><path d="M612,154 Q606,170 568,171" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5sthw)"/></g></g>
<g class="p5st-c"><g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 560 170;0 560 170;-2.4 560 170;-2.4 560 170;0 560 170"/>
<polygon points="150,170 560,170 560,214 186,214 186,284 150,284" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<line x1="218.3" y1="170" x2="218.3" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="286.7" y1="170" x2="286.7" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="355.0" y1="170" x2="355.0" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="423.3" y1="170" x2="423.3" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="491.7" y1="170" x2="491.7" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="192" x2="560" y2="192" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="237" x2="186" y2="237" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="260" x2="186" y2="260" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="214" x2="186" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<circle cx="150.0" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="218.3" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="286.7" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="355.0" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="423.3" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="491.7" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="560.0" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<line x1="168" y1="290" x2="168" y2="324" stroke="#E53009" stroke-width="3" marker-end="url(#p5stpf)"/>
<text x="182" y="316" fill="#E53009" font-size="17">Zug</text></g>
<g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 560 170;0 560 170;2.4 560 170;2.4 560 170;0 560 170"/>
<polygon points="150,170 560,170 560,126 186,126 186,56 150,56" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
<line x1="201.2" y1="170" x2="201.2" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="252.5" y1="170" x2="252.5" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="303.8" y1="170" x2="303.8" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="355.0" y1="170" x2="355.0" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="406.2" y1="170" x2="406.2" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="457.5" y1="170" x2="457.5" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="508.8" y1="170" x2="508.8" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="148" x2="560" y2="148" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="102" x2="186" y2="102" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="79" x2="186" y2="79" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="126" x2="186" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<circle cx="150.0" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="201.2" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="252.5" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="303.8" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="355.0" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="406.2" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="457.5" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="508.8" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="560.0" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<line x1="168" y1="50" x2="168" y2="16" stroke="#E53009" stroke-width="3" marker-end="url(#p5stpf)"/>
<text x="182" y="36" fill="#E53009" font-size="17">Zug</text></g>
<line x1="514" y1="170" x2="560" y2="170" stroke="#009EE3" stroke-width="6" stroke-linecap="round" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0;0;1;1;0"/></line>
<polygon points="434.0,126.0 446.0,126.0 446.0,214.0 434.0,214.0" fill="#004699"><animate attributeName="points" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="434.0,126.0 446.0,126.0 446.0,214.0 434.0,214.0;434.0,126.0 446.0,126.0 446.0,214.0 434.0,214.0;436.0,120.8 447.9,121.3 447.9,218.7 436.0,219.2;436.0,120.8 447.9,121.3 447.9,218.7 436.0,219.2;434.0,126.0 446.0,126.0 446.0,214.0 434.0,214.0"/></polygon><g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 560 170;0 560 170;-2.4 560 170;-2.4 560 170;0 560 170"/><rect x="420" y="214" width="40" height="14" rx="2" fill="#004699"/><line x1="431" y1="214" x2="431" y2="228" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="449" y1="214" x2="449" y2="228" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="421" y1="214" x2="459" y2="214" stroke="#00964E" stroke-width="5" stroke-linecap="round"/></g><g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 560 170;0 560 170;2.4 560 170;2.4 560 170;0 560 170"/><rect x="420" y="112" width="40" height="14" rx="2" fill="#004699"/><line x1="431" y1="112" x2="431" y2="126" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="449" y1="112" x2="449" y2="126" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="421" y1="126" x2="459" y2="126" stroke="#00964E" stroke-width="5" stroke-linecap="round"/></g><g fill="#7A858B" font-size="16" font-style="italic" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0;0;1;1;0"/><text x="604" y="110">Keine Durchdringung:</text><text x="604" y="129">Die Flansche drücken</text><text x="604" y="148">aufeinander</text><path d="M612,155 Q606,170 568,171" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5sthw)"/></g></g>
<g fill="#7A858B" font-size="16" font-style="italic"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.35;0.92;1" values="1;1;0;0;1"/><text x="500" y="84">Kopf: fest mit der</text><text x="500" y="103">Oberfläche verbunden</text><text x="500" y="250">Mutter: fest mit der</text><text x="500" y="269">Oberfläche verbunden</text><path d="M494,88 Q474,92 464,123" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5sthw)"/><path d="M494,254 Q474,250 464,217" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5sthw)"/></g>
</g>
</svg>
<p class="p5st-text">
<span class="p5st-ta"><strong>Ein Netz, gemeinsame Knoten:</strong> Die Flansche sind ein Stück, die Fuge bleibt zu.</span>
<span class="p5st-tb"><strong>Getrennte Netze, kein Kontakt:</strong> Die Flansche wissen nichts voneinander, am äußeren Rand <span style="display:inline;color:#E53009">durchdringen sie sich</span>.</span>
<span class="p5st-tc"><strong>Getrennte Netze mit Kontakt:</strong> Die Fuge geht an der Rohrwand auf, am äußeren Rand <span style="display:inline;color:#009EE3">drücken die Flansche aufeinander</span>.</span>
</p>
</div>
<!-- share-topology-schalter:ende -->

- Wenn `Share Topology` aus ist, dann braucht jede Fuge einen Kontakt. Erst er sagt Mechanical, dass sich die beiden Flächen nicht durchdringen dürfen.
- Wenn sich zwei Körper an Flächen berühren, dann legt Mechanical beim Einlesen der Geometrie selbst einen Kontakt an. Er steht unter `Connections → Contacts` und hat immer die Kontaktart `Bonded` (Verbund): Die Flächen sind wie verklebt.

!!! tip "Erkenntnis"
    Wenn es darauf ankommt, ob eine Fuge aufgeht oder zusammengedrückt wird, dann müssen Sie mit Kontakt rechnen, und zwar mit einer Kontaktart, die das Abheben zulässt. Mit `Share Topology` und mit `Bonded` (Verbund) bleibt die Fuge immer zu. Den Unterschied sehen Sie gleich im Beispiel, [am Flanschrohr](Flanschrohr_Share_Topology.md).

## Kontaktarten

Zwei Fragen unterscheiden die fünf Kontaktarten von Mechanical: Darf die Fuge abheben? Darf sie gleiten?

<!-- kontaktarten-animation:start -->
<figure style="text-align:center;">
<svg viewBox="0 0 960 288" width="960" style="max-width:100%;height:auto" role="img" aria-label="Die fünf Kontaktarten als Animation: An jedem Klotz wird erst nach oben gezogen, dann zur Seite geschoben. Bonded: nichts bewegt sich. No Separation: gleitet nur, Reibungszahl 0. Frictionless: hebt ab und gleitet, Reibungszahl 0. Rough: hebt nur ab, Reibungszahl unendlich. Frictional: hebt ab und gleitet erst, wenn die Reibung überwunden ist, Reibungszahl im Praktikum 0,12. Bonded und No Separation rechnen linear, die anderen drei nichtlinear.">
  <defs><marker id="p5kar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker></defs>
  <g font-family="Source Sans Pro, sans-serif" font-size="15" fill="#2E3639" text-anchor="middle">
    <g transform="translate(0 0)">
    <text x="96" y="28" font-weight="700" font-size="17" fill="#022541">Bonded</text>
    <text x="96" y="48" font-size="14" fill="#6b757a">Verbund</text>
    <rect x="21" y="150" width="150" height="26" fill="#DDE1E3" stroke="#2E3639"/>
    <g><animateTransform attributeName="transform" type="translate" dur="8s" repeatCount="indefinite" keyTimes="0;0.1;0.25;0.38;0.48;0.55;0.55;0.72;0.88;0.97;1" values="0 0;0 0;0 0;0 0;0 0;0 0;0 0;0 0;0 0;0 0;0 0"/>
      <rect x="60" y="110" width="72" height="40" fill="#E3F3FB" stroke="#2E3639"/>
      <line x1="96" y1="104" x2="96" y2="72" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.08;0.42;0.48;1" values="0;1;1;0;0"/></line>
      <line x1="136" y1="128" x2="168" y2="128" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.55;0.9;0.97;1" values="0;0;1;1;0;0"/></line>
    </g>
    <text x="96" y="204" fill="#2E3639">abheben: nein</text>
    <text x="96" y="226" fill="#2E3639">gleiten: nein</text>
    <text x="96" y="278" font-weight="700" fill="#022541">linear</text>
    <text x="288" y="28" font-weight="700" font-size="17" fill="#022541">No Separation</text>
    <text x="288" y="48" font-size="14" fill="#6b757a">kein Abheben</text>
    <rect x="213" y="150" width="150" height="26" fill="#DDE1E3" stroke="#2E3639"/>
    <g><animateTransform attributeName="transform" type="translate" dur="8s" repeatCount="indefinite" keyTimes="0;0.1;0.25;0.38;0.48;0.55;0.55;0.72;0.88;0.97;1" values="0 0;0 0;0 0;0 0;0 0;0 0;0 0;30 0;30 0;0 0;0 0"/>
      <rect x="252" y="110" width="72" height="40" fill="#E3F3FB" stroke="#2E3639"/>
      <line x1="288" y1="104" x2="288" y2="72" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.08;0.42;0.48;1" values="0;1;1;0;0"/></line>
      <line x1="328" y1="128" x2="360" y2="128" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.55;0.9;0.97;1" values="0;0;1;1;0;0"/></line>
    </g>
    <text x="288" y="204" fill="#2E3639">abheben: nein</text>
    <text x="288" y="226" fill="#009EE3">gleiten: ja</text>
    <text x="288" y="250" fill="#022541">μ = 0</text>
    <text x="288" y="278" font-weight="700" fill="#022541">linear</text>
    <text x="480" y="28" font-weight="700" font-size="17" fill="#022541">Frictionless</text>
    <text x="480" y="48" font-size="14" fill="#6b757a">reibungsfrei</text>
    <rect x="405" y="150" width="150" height="26" fill="#DDE1E3" stroke="#2E3639"/>
    <g><animateTransform attributeName="transform" type="translate" dur="8s" repeatCount="indefinite" keyTimes="0;0.1;0.25;0.38;0.48;0.55;0.55;0.72;0.88;0.97;1" values="0 0;0 0;0 -20;0 -20;0 0;0 0;0 0;30 0;30 0;0 0;0 0"/>
      <rect x="444" y="110" width="72" height="40" fill="#E3F3FB" stroke="#2E3639"/>
      <line x1="480" y1="104" x2="480" y2="72" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.08;0.42;0.48;1" values="0;1;1;0;0"/></line>
      <line x1="520" y1="128" x2="552" y2="128" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.55;0.9;0.97;1" values="0;0;1;1;0;0"/></line>
    </g>
    <text x="480" y="204" fill="#009EE3">abheben: ja</text>
    <text x="480" y="226" fill="#009EE3">gleiten: ja</text>
    <text x="480" y="250" fill="#022541">μ = 0</text>
    <text x="480" y="278" font-weight="700" fill="#E5007D">nichtlinear</text>
    <text x="672" y="28" font-weight="700" font-size="17" fill="#022541">Rough</text>
    <text x="672" y="48" font-size="14" fill="#6b757a">rau</text>
    <rect x="597" y="150" width="150" height="26" fill="#DDE1E3" stroke="#2E3639"/>
    <polygon points="636,151 636,150 642,146 648,150 654,146 660,150 666,146 672,150 678,146 684,150 690,146 696,150 702,146 708,150 708,151" fill="#DDE1E3" stroke="#2E3639"/>
    <g><animateTransform attributeName="transform" type="translate" dur="8s" repeatCount="indefinite" keyTimes="0;0.1;0.25;0.38;0.48;0.55;0.55;0.72;0.88;0.97;1" values="0 0;0 0;0 -20;0 -20;0 0;0 0;0 0;0 0;0 0;0 0;0 0"/>
      <rect x="636" y="110" width="72" height="36" fill="#E3F3FB" stroke="#2E3639"/>
      <polygon points="636,145 636,150 642,146 648,150 654,146 660,150 666,146 672,150 678,146 684,150 690,146 696,150 702,146 708,150 708,145" fill="#E3F3FB" stroke="none"/>
      <polyline points="636,150 642,146 648,150 654,146 660,150 666,146 672,150 678,146 684,150 690,146 696,150 702,146 708,150" fill="none" stroke="#2E3639"/>
      <line x1="672" y1="104" x2="672" y2="72" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.08;0.42;0.48;1" values="0;1;1;0;0"/></line>
      <line x1="712" y1="128" x2="744" y2="128" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.55;0.9;0.97;1" values="0;0;1;1;0;0"/></line>
    </g>
    <text x="672" y="204" fill="#009EE3">abheben: ja</text>
    <text x="672" y="226" fill="#2E3639">gleiten: nein</text>
    <text x="672" y="250" fill="#022541">μ = ∞</text>
    <text x="672" y="278" font-weight="700" fill="#E5007D">nichtlinear</text>
    <text x="864" y="28" font-weight="700" font-size="17" fill="#022541">Frictional</text>
    <text x="864" y="48" font-size="14" fill="#6b757a">Reibung</text>
    <rect x="789" y="150" width="150" height="26" fill="#DDE1E3" stroke="#2E3639"/>
    <polygon points="828,151 828,150 834,148 840,150 846,148 852,150 858,148 864,150 870,148 876,150 882,148 888,150 894,148 900,150 900,151" fill="#DDE1E3" stroke="#2E3639"/>
    <g><animateTransform attributeName="transform" type="translate" dur="8s" repeatCount="indefinite" keyTimes="0;0.1;0.25;0.38;0.48;0.55;0.66;0.76;0.88;0.97;1" values="0 0;0 0;0 -20;0 -20;0 0;0 0;0 0;30 0;30 0;0 0;0 0"/>
      <rect x="828" y="110" width="72" height="38" fill="#E3F3FB" stroke="#2E3639"/>
      <polygon points="828,147 828,150 834,148 840,150 846,148 852,150 858,148 864,150 870,148 876,150 882,148 888,150 894,148 900,150 900,147" fill="#E3F3FB" stroke="none"/>
      <polyline points="828,150 834,148 840,150 846,148 852,150 858,148 864,150 870,148 876,150 882,148 888,150 894,148 900,150" fill="none" stroke="#2E3639"/>
      <line x1="864" y1="104" x2="864" y2="72" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.08;0.42;0.48;1" values="0;1;1;0;0"/></line>
      <line x1="904" y1="128" x2="936" y2="128" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.55;0.9;0.97;1" values="0;0;1;1;0;0"/></line>
    </g>
    <text x="864" y="204" fill="#009EE3">abheben: ja</text>
    <text x="864" y="226" fill="#009EE3">gleiten: erst nach Haften</text>
    <text x="864" y="250" fill="#022541">0 &lt; μ &lt; ∞</text>
    <text x="864" y="278" font-weight="700" fill="#E5007D">nichtlinear</text>
    </g>
  </g>
</svg>
  <figcaption>An jedem Klotz wird erst nach oben gezogen, dann zur Seite geschoben. μ ist die Reibungszahl, bei <code>Frictional</code> (Reibung) tragen Sie sie selbst ein (im Praktikum 0,12).</figcaption>
</figure>
<!-- kontaktarten-animation:ende -->

Die letzte Zeile sagt, ob die Rechnung mit dieser Kontaktart linear oder nichtlinear ist. Was das bedeutet, klären Sie gleich [am Flanschrohr](Flanschrohr_Share_Topology.md#was-heit-linear), hier genügt der Überblick.

In diesem Praktikum brauchen Sie zwei davon: `Bonded` (Verbund) und `Frictional` (Reibung).
