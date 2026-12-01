---
layout: archive
title: "Research"
permalink: /research/
redirect_from:
  - /publications/
author_profile: true
---

{% include base_path %}

<div class="wordwrap">You can find a full list of my articles on <a href="{{site.author.googlescholar}}">my Google Scholar profile</a>.</div> 

{% assign topics = site.research | sort: "order" %}
{% for topic in topics %}
<hr class="research-divider">

<h1 id="{{ topic.title | slugify }}">{{ topic.title }}</h1>

{{ topic.content }}

{% include research-publications.html category=topic.publications %}
{% endfor %}
