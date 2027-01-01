---
layout: single
title: "Galeria de arte não linear"
title_icon: "fas fa-palette"
permalink: /pt/NonlinearArt/
lang: pt-BR
original_url: /NonlinearArt/
author_profile: true
---

---

🔬✨ Sistemas não lineares são estruturas matemáticas fascinantes que dão origem a padrões intrincados, à beleza do caos e à complexidade emergente. Esta galeria reúne “obras de arte matemática” cuidadosamente selecionadas — algumas provenientes de minha pesquisa, outras amplamente conhecidas na literatura científica.

💡✨ Embora estas visualizações se fundamentem em matemática rigorosa e modelos computacionais, seu apelo artístico transcende a ciência. Cada imagem capta a elegância dos fractais, atratores, interações de ondas e bifurcações, revelando a beleza oculta dos sistemas complexos.

🔍✨ Explore, amplie as imagens e mergulhe nas maravilhas da matemática não linear. Seja você cientista, artista ou simplesmente alguém que aprecia a beleza, convido-o a descobrir como a matemática se transforma em arte, a elegância do caos e a ordem que emerge da aleatoriedade.

🖼️ Aprecie a galeria!

---

<div class="ac-catalog ac-art-catalog">
{% for art in site.NonlinearArt %}
  {% assign pt_record = site.pages | where: 'record_collection', 'NonlinearArt' | where: 'record_title', art.title | first %}
  {% assign pt_record_url = pt_record.url | default: art.url %}
  <article class="ac-art-card">
    <div class="ac-art-header">
      <h2 class="ac-art-title"><a href="{{ pt_record_url | relative_url }}">{{ art.title_pt | default: art.title | escape }}</a></h2>
      <p>{{ art.description_pt | default: art.description | escape }}</p>
    </div>
    {% include editorial-art.html record=art %}
  </article>
{% endfor %}
</div>




---


