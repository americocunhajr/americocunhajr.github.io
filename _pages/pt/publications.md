---
layout: single
title: "Publicações"
title_icon: "far fa-file-alt"
description: "Artigos científicos, livros, trabalhos em congressos e preprints de Americo Cunha Jr em matemática aplicada, mecânica computacional, quantificação de incertezas e dinâmica não linear."
permalink: /pt/publications/
lang: pt-BR
original_url: /publications/
collection: publications
entries_layout: list
author_profile: true
---

---

<div class="ac-catalog ac-publication-catalog">
{% assign SortedPublications = site.publications | sort: "year" | reverse %}
{% assign CurrentYear = 0 %}
{% for pub in SortedPublications %}
  {% assign pt_record = site.pages | where: 'record_collection', 'publications' | where: 'record_title', pub.title | first %}
  {% assign pt_record_url = pt_record.url | default: pub.url %}
  {% assign PubYear = pub.year | strip | plus: 0 %}
  {% if PubYear > 0 and PubYear != CurrentYear %}
    <h2 class="ac-year">{{ PubYear }}</h2>
    {% assign CurrentYear = PubYear %}
  {% endif %}
  <article class="ac-record-card">
    <div class="ac-record-copy">
      <h3 class="ac-record-title"><a href="{{ pt_record_url | relative_url }}">{{ pub.title | escape }}</a></h3>
      {% include editorial-publication.html record=pub %}
    </div>
    {% if pub.image %}
      {% assign image_path = pub.image | prepend: '/publications/' | relative_url %}
      <a class="ac-record-image" href="{{ image_path }}" target="_blank" rel="noopener" title="Abrir figura da publicação em tamanho original">
        <img src="{{ image_path }}" alt="Figura da publicação {{ pub.title | escape }}" loading="lazy" decoding="async">
      </a>
    {% endif %}
  </article>
{% endfor %}
</div>

---

⚠️© *Aviso de direitos autorais: diversas publicações apresentadas acima têm seus direitos autorais reservados às editoras ou aos autores. Estão disponíveis aqui exclusivamente para fins educacionais e acadêmicos. Todos os direitos de reprodução ou distribuição, sob qualquer forma, estão reservados.*
