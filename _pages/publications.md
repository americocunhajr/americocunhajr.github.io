---
layout: single
title: "Publications"
title_icon: "far fa-file-alt"
description: "Journal articles, books, conference papers and preprints by Americo Cunha Jr on applied mathematics, computational mechanics, uncertainty quantification and nonlinear dynamics."
permalink: /publications/
collection: publications
entries_layout: list
author_profile: true
---

---

<div class="ac-catalog ac-publication-catalog">
{% assign SortedPublications = site.publications | sort: "year" | reverse %}
{% assign CurrentYear = 0 %}
{% for pub in SortedPublications %}
  {% assign PubYear = pub.year | strip | plus: 0 %}
  {% if PubYear > 0 and PubYear != CurrentYear %}
    <h2 class="ac-year">{{ PubYear }}</h2>
    {% assign CurrentYear = PubYear %}
  {% endif %}
  <article class="ac-record-card">
    <div class="ac-record-copy">
      <h3 class="ac-record-title"><a href="{{ pub.url | relative_url }}">{{ pub.title | escape }}</a></h3>
      {% include editorial-publication.html record=pub %}
    </div>
    {% if pub.image %}
      {% assign image_path = pub.image | prepend: '/publications/' | relative_url %}
      <a class="ac-record-image" href="{{ image_path }}" target="_blank" rel="noopener" title="Open publication figure at full size">
        <img src="{{ image_path }}" alt="Publication figure for {{ pub.title | escape }}" loading="lazy" decoding="async">
      </a>
    {% endif %}
  </article>
{% endfor %}
</div>

---

⚠️© *Copyright Notice: Several publications presented above are copyrighted by either a publisher or the authors. They are available here for educational and academic use only. All rights of reproduction or distribution in any form are reserved.*
