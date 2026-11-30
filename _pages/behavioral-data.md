---
layout: single
title: "Behavioral Data Repository"
permalink: /behavioral-data/
author_profile: true
redirect_from:
  - /code-and-data/
  - /similarity-data/
---

Trial-level human behavioral data, mostly from studies associated with my lab, as CSV. Each dataset has a README with the task, the columns, and the citation to use. Cite that paper if you use a dataset. A pointer to this page is enough if you use several.

The similarity matrices that used to be posted on their own are in the [classic similarity matrices]({{ '/behavioral-data/datasets/similarity/classic-similarity-matrices/README.md' | relative_url }}) folder, as the original MATLAB files plus a long-form `pairs.csv`.

![Number of trials in each dataset]({{ '/behavioral-data/figures/trial-counts.svg' | relative_url }})

{% assign order = "sequential-choice|cue-based-multi-attribute|risky-gamble-choice|wisdom-of-crowds|working-memory-recognition|judgment-and-decision-making|developmental|similarity" | split: "|" %}

{% for domain in order %}
{% case domain %}
{% when "sequential-choice" %}{% assign heading = "Sequential choice" %}
{% when "cue-based-multi-attribute" %}{% assign heading = "Cue-based choice" %}
{% when "risky-gamble-choice" %}{% assign heading = "Risky and gamble choice" %}
{% when "wisdom-of-crowds" %}{% assign heading = "Wisdom of crowds" %}
{% when "working-memory-recognition" %}{% assign heading = "Recognition and recall" %}
{% when "judgment-and-decision-making" %}{% assign heading = "Judgment and decision making" %}
{% when "developmental" %}{% assign heading = "Developmental" %}
{% when "similarity" %}{% assign heading = "Similarity" %}
{% endcase %}
<h3>{{ heading }}</h3>
<table>
  <thead>
    <tr>
      <th>Dataset</th>
      <th>People</th>
      <th>Trials</th>
      <th>Files</th>
    </tr>
  </thead>
  <tbody>
    {% for row in site.data.repository %}
      {% if row.domain == domain %}
        <tr>
          <td><a href="{{ '/behavioral-data/' | append: row.path | append: '/README.md' | relative_url }}">{{ row.origin }}</a></td>
          <td>{% if row.nParticipants == blank %}—{% else %}{{ row.nParticipants }}{% endif %}</td>
          <td>{% if row.nTrials == blank %}—{% else %}{{ row.nTrials }}{% endif %}</td>
          <td>
            {% assign bits = row.files | split: ";" %}
            {% for bit in bits %}
              {% unless bit contains " " %}
                <a href="{{ '/behavioral-data/' | append: row.path | append: '/' | append: bit | relative_url }}">{{ bit }}</a>{% unless forloop.last %} · {% endunless %}
              {% endunless %}
            {% endfor %}
          </td>
        </tr>
      {% endif %}
    {% endfor %}
  </tbody>
</table>
{% endfor %}

## Still in their own repositories

These are not copied into this archive.

- [categoryInvariance](https://github.com/mdlee/categoryInvariance), 28 category-learning datasets (Danileiko and Lee, 2018), also on [OSF](https://osf.io/j95q6/)
- [orientationModeling](https://github.com/mdlee/orientationModeling), orientation reproduction in perception, working memory, and similarity
- [intertemporalChoice](https://github.com/mdlee/intertemporalChoice), delay discounting
- [anchoringInTheYears](https://github.com/mdlee/anchoringInTheYears), event-year anchoring
- [citizenFrogs](https://github.com/mdlee/citizenFrogs), frog identification judgments
- [delayedRecognitionSpanTask](https://github.com/mdlee/delayedRecognitionSpanTask), marmoset delayed recognition span
