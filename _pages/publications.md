---
layout: single
title: "Publications"
permalink: /publications/
author_profile: true
---

Submitted manuscripts are listed first. In-press papers follow, then published papers, newest year first. Within a year the order is books, journal articles, conference papers, chapters, then the rest, and higher numbers come first. The title opens the paper’s page, where its J, C, or other label is shown. The chronological lists are on the [CV]({{ '/cv/' | relative_url }}#publications).

<style>
.pub-filters { margin: 1em 0 1.4em; }
.pub-filters button { margin: 0 0.35em 0.35em 0; }
.pub-filters button[aria-pressed="true"] { font-weight: bold; }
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

{% assign submitted = site.publications | where: "status", "submitted" | sort: "title" %}
<div id="pub-submitted">
<h2>Submitted</h2>
<ul class="pub-index">
{% for p in submitted %}
{% include publication-index-item.html %}
{% endfor %}
</ul>
</div>

<ul class="pub-index">
{% assign pool = site.publications | where: "status", "in-press" %}
{% include publication-year-groups.html %}
{% assign pool = site.publications | where: "status", "published" %}
{% include publication-year-groups.html %}
</ul>

<script>
(function () {
  var buttons = document.querySelectorAll(".pub-filters button");
  var rows = document.querySelectorAll("[data-topics]");
  var submittedBlock = document.getElementById("pub-submitted");
  function known(topic) {
    if (topic === "all" || topic === "submitted") return true;
    if (document.querySelector('.pub-filters button[data-topic="' + topic + '"]')) return true;
    for (var i = 0; i < rows.length; i++) {
      if ((rows[i].getAttribute("data-topics") || "").split(/\s+/).indexOf(topic) !== -1) return true;
    }
    return false;
  }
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
  function choose(topic) {
    if (window.history && history.replaceState) {
      history.replaceState(null, "", topic === "all" ? location.pathname + location.search : "#" + topic);
    }
    apply(topic);
  }
  buttons.forEach(function (button) {
    button.addEventListener("click", function () {
      choose(button.getAttribute("data-topic"));
    });
  });
  document.querySelectorAll(".pub-tag").forEach(function (tag) {
    tag.addEventListener("click", function () {
      choose(tag.getAttribute("data-topic"));
    });
  });
  var initial = (location.hash || "#all").replace("#", "");
  if (!known(initial)) initial = "all";
  apply(initial);
})();
</script>
