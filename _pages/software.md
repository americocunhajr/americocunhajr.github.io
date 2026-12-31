---
layout: single
title: "Software"
title_icon: "fas fa-code"
description: "Open-source scientific software by Americo Cunha Jr for nonlinear dynamics, energy harvesting, uncertainty quantification, epidemiological modeling and computational mathematics."
permalink: /software/
collection: software
entries_layout: list
author_profile: true
---

---

<div class="ac-catalog ac-software-catalog">
{% assign softwares = site.software | sort: "title" %}
{% for soft in softwares %}
  <article class="ac-record-card ac-software-card">
    {% if soft.logo %}
      {% if soft.logo contains '://' %}{% assign image_path = soft.logo %}{% else %}{% assign image_path = soft.logo | prepend: '/software/' | relative_url %}{% endif %}
      <a class="ac-record-image" href="{{ soft.url | relative_url }}" title="{{ soft.title | escape }}">
        <img src="{{ image_path }}" alt="{{ soft.title | escape }} logo" loading="lazy" decoding="async">
      </a>
    {% endif %}
    <div class="ac-record-copy">
      <h3 class="ac-record-title"><a href="{{ soft.url | relative_url }}">{{ soft.title | escape }}</a></h3>
      {% include editorial-software.html record=soft %}
    </div>
  </article>
{% endfor %}
</div>

---

### 📌 **Notes**
- 🛠️ *All of these computational tools are **open-source** and available for **academic and research use**. They serve various applications in nonlinear dynamics, energy harvesting, epidemic modeling, uncertainty quantification, machine learning, etc.*
- 📬 *Feel free to **contact me** if you have questions or would like to contribute.*

