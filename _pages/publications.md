---
layout: single
title: "Publications"
permalink: /publications/
author_profile: true
---

Papers are listed once, newest first. In-press papers are at the top. The title opens the citation and the rest of the links. The numbered chronological lists are on the [CV]({{ '/cv/' | relative_url }}#publications).

<style>
.pub-filters { margin: 1em 0 1.4em; }
.pub-filters button { margin: 0 0.35em 0.35em 0; }
.pub-filters button[aria-pressed="true"] { font-weight: bold; }
.pub-topics { color: #666; }
</style>

<div class="pub-filters">
  <button type="button" data-topic="all">All</button>
  <button type="button" data-topic="representative">Representative</button>
  <button type="button" data-topic="submitted">Submitted</button>
  <button type="button" data-topic="bayes">Bayes</button>
  <button type="button" data-topic="decision-making">Decision making</button>
  <button type="button" data-topic="memory">Memory and clinical</button>
  <button type="button" data-topic="wisdom">Wisdom of the crowd</button>
  <button type="button" data-topic="representation">Representation</button>
  <button type="button" data-topic="perception">Perception and visualization</button>
  <button type="button" data-topic="problem-solving">Problem solving</button>
  <button type="button" data-topic="commentaries">Commentaries and other</button>
</div>

{% assign inpress = site.publications | where: "status", "in-press" | sort: "date" | reverse %}
{% assign published = site.publications | where: "status", "published" | sort: "date" | reverse %}
<ul class="pub-index">
{% for p in inpress %}
{% include publication-index-item.html %}
{% endfor %}
{% for p in published %}
{% include publication-index-item.html %}
{% endfor %}
</ul>

{% assign submitted = site.publications | where: "status", "submitted" | sort: "title" %}
<div id="pub-submitted">
<h2>Submitted</h2>
<ul class="pub-index">
{% for p in submitted %}
{% include publication-index-item.html %}
{% endfor %}
</ul>
</div>

<script>
(function () {
  var buttons = document.querySelectorAll(".pub-filters button");
  var rows = document.querySelectorAll("[data-topics]");
  var submittedBlock = document.getElementById("pub-submitted");
  function apply(topic) {
    buttons.forEach(function (button) {
      button.setAttribute("aria-pressed", button.getAttribute("data-topic") === topic ? "true" : "false");
    });
    rows.forEach(function (row) {
      var topics = (row.getAttribute("data-topics") || "").split(/\s+/);
      var show = topic === "all" || topics.indexOf(topic) !== -1;
      row.style.display = show ? "" : "none";
    });
    if (submittedBlock) {
      submittedBlock.style.display = (topic === "all" || topic === "submitted") ? "" : "none";
    }
  }
  buttons.forEach(function (button) {
    button.addEventListener("click", function () {
      var topic = button.getAttribute("data-topic");
      if (window.history && history.replaceState) {
        history.replaceState(null, "", topic === "all" ? location.pathname + location.search : "#" + topic);
      }
      apply(topic);
    });
  });
  var initial = (location.hash || "#all").replace("#", "");
  if (!document.querySelector('.pub-filters button[data-topic="' + initial + '"]')) {
    initial = "all";
  }
  apply(initial);
})();
</script>
