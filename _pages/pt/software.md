---
layout: single
title: "Software"
title_icon: "fas fa-code"
description: "Software científico de código aberto de Americo Cunha Jr para dinâmica não linear, sistemas coletores de energia, quantificação de incertezas, modelagem epidemiológica e matemática computacional."
permalink: /pt/software/
lang: pt-BR
original_url: /software/
collection: software
entries_layout: list
author_profile: true
---

---

<div class="ac-catalog ac-software-catalog">
{% assign softwares = site.software | sort: "title" %}
{% for soft in softwares %}
  {% assign pt_record = site.pages | where: 'record_collection', 'software' | where: 'record_title', soft.title | first %}
  {% assign pt_record_url = pt_record.url | default: soft.url %}
  <article class="ac-record-card ac-software-card">
    {% if soft.logo %}
      {% if soft.logo contains '://' %}{% assign image_path = soft.logo %}{% else %}{% assign image_path = soft.logo | prepend: '/software/' | relative_url %}{% endif %}
      <a class="ac-record-image" href="{{ pt_record_url | relative_url }}" title="{{ soft.title | escape }}">
        <img src="{{ image_path }}" alt="{{ soft.title | escape }} — logotipo" loading="lazy" decoding="async">
      </a>
    {% endif %}
    <div class="ac-record-copy">
      <h3 class="ac-record-title"><a href="{{ pt_record_url | relative_url }}">{{ soft.title | escape }}</a></h3>
      {% include editorial-software.html record=soft %}
    </div>
  </article>
{% endfor %}
</div>

---

### 📌 **Observações**
- 🛠️ *Todas estas ferramentas computacionais são de **código aberto** e estão disponíveis para **uso acadêmico e de pesquisa**. Destinam-se a aplicações em dinâmica não linear, sistemas coletores de energia, modelagem de epidemias, quantificação de incertezas, aprendizado de máquina, entre outras.*
- 📬 *Entre em **contato** se tiver dúvidas ou quiser contribuir.*

