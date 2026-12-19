---
layout: single
title: "🖥️ Software"
description: "Open-source scientific software by Americo Cunha Jr for nonlinear dynamics, energy harvesting, uncertainty quantification, epidemiological modeling and computational mathematics."
permalink: /software/
collection: software
entries_layout: list
author_profile: true
---

---

{% assign softwares = site.software | sort: "title" %}

{% for soft in softwares %}
{% assign logo_w = soft.logo_width | default: 150 %}
<table style="width:100%; margin-bottom: 15px; border-collapse:collapse; border: none; table-layout: fixed; border-spacing: 0;">
  <tr>
    <!-- Software Logo -->
    <td style="width: {{ logo_w }}px; text-align: center; vertical-align: middle; border: none;">
      <img src="{{ soft.logo }}" alt="{{ Logo }} logo" style="width: {{ logo_w }}px; height: auto;">
    </td>

    <!-- Software Name & Description -->
    <td style="padding-left: 15px; vertical-align: middle; border: none;">
      <h3 style="margin-bottom: 5px; font-size: 18px; color: #3f51b5;">{{ soft.title }}</h3>
      <span style="font-size: 14px; color: #777;">{{ soft.description }}</span><br>

      <!-- Links: GitHub, Docs, Download -->
      {% if soft.url %}
      <a href="{{ soft.website }}" target="_blank" class="btn btn-outline-primary btn-sm">🌐 URL</a>
      {% endif %}
      
      {% if soft.github %}
      <a href="{{ soft.github }}" target="_blank" class="btn btn-outline-primary btn-sm">💻 GitHub</a>
      {% endif %}

      {% if soft.docs %}
      <a href="{{ soft.docs }}" target="_blank" class="btn btn-outline-primary btn-sm">📖 Documentation</a>
      {% endif %}

      {% if soft.download %}
      <a href="{{ soft.download }}" target="_blank" class="btn btn-outline-primary btn-sm">⬇️ Download</a>
      {% endif %}
    </td>
  </tr>
</table>
{% endfor %}

---

### 📌 **Notes**
- 🛠️ *All of these computational tools are **open-source** and available for **academic and research use**. They serve various applications in nonlinear dynamics, energy harvesting, epidemic modeling, uncertainty quantification, machine learning, etc.*
- 📬 *Feel free to **contact me** if you have questions or would like to contribute.*

